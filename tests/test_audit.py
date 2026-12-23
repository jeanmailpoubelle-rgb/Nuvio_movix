"""Deterministic audit coverage, classification, privacy and process-bound checks."""
import importlib.util
import base64
import hashlib
import io
import json
import os
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import types
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('audit', ROOT / 'scripts/audit.py')
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.registry = audit.read(audit.REGISTRY)
        self.endpoints = audit.configuration(self.registry)
        self.manifest = audit.manifests(self.registry)

    def jobs(self, **kwargs):
        return audit.make_jobs(self.registry, self.endpoints, self.manifest, **dict(profile='deep', runtime='both', **kwargs))

    @unittest.skipUnless(shutil.which('ffmpeg'), 'FFmpeg is optional for offline checks')
    def test_video_start_decodes_a_local_hls_segment_and_declines_encrypted_media(self):
        from media_probe import probe_video_start

        video = subprocess.run(
            ['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=size=64x64:rate=25',
             '-frames:v','8','-c:v','mpeg2video','-f','mpegts','pipe:1'],
            check=True,capture_output=True,timeout=10,
        ).stdout
        url = 'https://media.example/start.m3u8'

        def response(body, target):
            stream = io.BytesIO(body)
            stream.status,stream.url,stream.headers = 200,target,{}
            return stream

        item = {'format':'m3u8','url':url,'headers':{}}
        with patch('urllib.request.urlopen',side_effect=[
            response(b'#EXTM3U\n#EXTINF:4,\nchunk.ts\n',url),
            response(video,'https://media.example/chunk.ts'),
        ]):
            result = probe_video_start(item)
            self.assertEqual((result['status'],result['frames']),('decoded',3))
        with patch('urllib.request.urlopen',return_value=response(
            b'#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,URI="key"\n#EXTINF:4,\nchunk.ts\n',url
        )) as fetch:
            result = probe_video_start(item)
            self.assertEqual(result['reason'],'encrypted-media-not-sampled')
            self.assertEqual(fetch.call_count,1)

    def test_hls_probe_flags_complete_image_even_on_http_206(self):
        from quickjs_check import probe_media

        png = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAACklEQVR4nGNgAAAAAgABSK+kcQAAAABJRU5ErkJggg==')

        def response(body, status, url, content_range=''):
            stream = io.BytesIO(body)
            stream.status, stream.url = status, url
            stream.headers = {'Content-Range': content_range}
            return stream

        item = {'format': 'm3u8', 'url': 'https://media.example/start.m3u8', 'headers': {}}
        segment = 'https://media.example/chunk'
        for total, expected in [(len(png), False), (50000, True)]:
            with self.subTest(total=total), patch('urllib.request.urlopen', side_effect=[
                response(b'#EXTM3U\n#EXTINF:4,\nchunk\n', 200, item['url']),
                response(png, 206, segment, f'bytes 0-{len(png)-1}/{total}'),
            ]):
                result = probe_media(item)
                self.assertEqual(result['ok'], expected)
                if not expected:
                    self.assertEqual(result['reason'], 'image-placeholder')

    def test_unsupported_hosts_stay_visible_even_when_another_stream_works(self):
        events=[{'stage':'extra-inventory','data':{'unsupported':{'newhost.example':1,'https://bad.example/private?token=x':1,'zero.example':0}}}]
        summary={'sources':1,'resolver_events':events,'http_failures':[]}
        status,issues=audit.classify(summary,[{'ok':True}],[{'ok':True}],set())
        self.assertEqual(status,'attention');self.assertIn('unsupported-host-advertised',issues)
        self.assertEqual(audit.unsupported_hosts(events),['newhost.example'])
        status,issues=audit.classify({**summary,'resolver_events':[{'stage':'selection','data':{'unsupported':1}}]},[{'ok':True}],[{'ok':True}],set())
        self.assertEqual(status,'attention');self.assertIn('unsupported-host-advertised',issues)

    def test_inventory_covers_every_active_provider_and_existing_sources(self):
        active = {audit.provider_name(p) for p in self.manifest['scrapers'] if p['enabled']}
        self.assertEqual({audit.provider_family(p, self.endpoints) for p in active}, {i['provider'] for i in self.registry['integrations']})
        for item in self.registry['integrations']:
            for key in item['config']:
                audit.lookup(self.endpoints, key)
            for source in item['source']:
                self.assertTrue((ROOT / source).is_file(), source)

    def test_full_name_audio_reference_belongs_to_extra_worker(self):
        jobs = self.jobs(cases=['spiderverse-labels'])
        self.assertTrue(jobs)
        self.assertEqual({'movix-extra'}, {j['provider'] for j in jobs})
        self.assertTrue(all(j['args']==['324857','movie',None,None] for j in jobs))

    def test_flash_placeholder_case_exercises_catalogue_worker(self):
        jobs = self.jobs(cases=['flash-uqload'])
        self.assertTrue(jobs)
        self.assertEqual({'nakios'}, {j['provider'] for j in jobs})
        self.assertTrue(all(j['args']==['60735','tv',1,1] for j in jobs))

    def test_voe_movie_reference_belongs_to_shared_frembed_host_worker(self):
        jobs = self.jobs(cases=['voe-your-name'])
        self.assertTrue(jobs)
        self.assertEqual({'frembed-hosts'}, {j['provider'] for j in jobs})
        self.assertTrue(all(j['args']==['372058','movie',None,None] for j in jobs))

    def test_ids_unique_and_movies_only_provider_excludes_series(self):
        jobs = self.jobs()
        self.assertEqual(len(jobs), len({j['id'] for j in jobs}))
        self.assertFalse(any(j['args'][1] != 'movie' for j in jobs if j['provider'] == 'yablom'))
        self.assertFalse(any(j['provider'] == 'purstream' for j in jobs))

    def test_dedicated_anime_manifest_has_own_cases_and_keyless_metadata(self):
        root = audit.read(ROOT / 'plugins/sources-fr-plus/manifest.json')
        self.assertFalse(any(Path(p['filename']).stem == 'anime-sama' for p in root['scrapers']))
        jobs = self.jobs(providers=['anime-sama'])
        self.assertTrue(jobs)
        self.assertTrue(all(j['filename'].startswith('plugins/anime-sama-plus/') and (j.get('input_metadata') or '/ippo-native-2-1/' in j['id'] or not j['needs_key']) for j in jobs))
        self.assertFalse(any(j['args'][0] == '603' for j in jobs))
        self.assertTrue(any(j['args'] == ['95479', 'tv', 2, 1] for j in jobs))
        self.assertTrue(any(j['args'] == ['95479', 'tv', 3, 1] for j in jobs))
        late = [j for j in jobs if j['args'] == ['95479', 'tv', 2, 22]]
        self.assertEqual({'tv', 'mobile'}, {j['runtime'] for j in late})
        self.assertEqual(set(self.endpoints['animeSama']['hostEntries']), {j['scraper_id'] for j in late})
        self.assertTrue(all(j['episode_reference'] == {'group': '/catalogue/jujutsu-kaisen/saison2/', 'index': 21} for j in late))
        ace = [j for j in jobs if j['args'] == ['60761', 'tv', 1, 1]]
        self.assertEqual(set(self.endpoints['animeSama']['hostEntries']), {j['scraper_id'] for j in ace})
        self.assertTrue(all(j['episode_reference'] == {'group': '/catalogue/ace-of-diamond/saison1/', 'index': 0} for j in ace))
        aot = [j for j in jobs if j['args'] == ['1429', 'tv', 1, 1]]
        self.assertEqual(set(self.endpoints['animeSama']['hostEntries']), {j['scraper_id'] for j in aot})
        self.assertTrue(all(j['episode_reference'] == {'group': '/catalogue/shingeki-no-kyojin/saison1/', 'index': 0} for j in aot))
        self.assertTrue(all(j.get('episode_reference') for j in jobs if j['args'][0] == '95479'))
        others = self.jobs(providers=['movix'])
        self.assertFalse(any(j['id'].split('/')[2] in ['jjk', 'jjk-seasonal', 'jjk-season3'] for j in others))
        self.assertFalse(any(j['id'].split('/')[2] in ['jjk-seasonal', 'jjk-season3'] for j in others))
        self.assertTrue(any(j['id'].split('/')[2] == 'jjk-api-cinemeta' and j['args'] == ['95479', 'tv', 2, 1] for j in others))
        self.assertTrue(any(j['args'] == ['95479', 'tv', 1, 20] for j in others))

    def test_mirror_and_host_inventory_expands_configuration(self):
        self.endpoints['catalogue']['mirrors'].append('https://new.example')
        jobs = self.jobs(integrations=['catalogue-mirrors', 'shared-hosts'])
        self.assertEqual(2 * len(self.endpoints['catalogue']['mirrors']), sum(j['helper'] == 'catalogue-mirror' for j in jobs))
        self.assertEqual(set(self.endpoints['hosts']) | {'lulu'}, {j['value'] for j in jobs if j['helper'] == 'host'})

    def test_custom_mapping_references_are_owned_by_extra_and_have_an_isolated_helper(self):
        jobs = self.jobs(cases=['jjk-custom-seasonal', 'jjk-custom-continuous'])
        self.assertTrue(jobs)
        self.assertEqual({'movix-extra'}, {j['provider'] for j in jobs})
        focused = self.jobs(cases=['jjk-custom-seasonal'], integrations=['custom-episode-mapping'])
        self.assertEqual(2, len(focused))
        self.assertTrue(all(j['helper'] == 'custom-episode-recovery' and not j['needs_key'] for j in focused))
        self.assertTrue(all(j['episode_reference']['to'] == {'season': 1, 'episode': 25} for j in focused))
        defaults = self.jobs(integrations=['custom-episode-mapping'])
        self.assertEqual(2, len(defaults))
        self.assertTrue(all(j['args'] == ['95479', 'tv', 2, 1] for j in defaults))
        self.assertFalse(self.jobs(cases=['matrix'], integrations=['custom-episode-mapping']))

    def test_focus_does_not_include_normal_or_other_integrations(self):
        jobs = self.jobs(providers=['nakios'], cases=['office'], integrations=['vidzy'])
        self.assertEqual(2, len(jobs))
        self.assertEqual({'vidzy'}, {j['helper'] for j in jobs})
        self.assertEqual({'2316'}, {j['args'][0] for j in jobs})

    def test_anime_family_expands_all_entries_and_exact_entry_filter_can_isolate_legacy_ansembed(self):
        all_jobs = self.jobs(providers=['anime-sama'], cases=['jjk-season2-22'])
        self.assertEqual(set(self.endpoints['animeSama']['hostEntries']), {j['scraper_id'] for j in all_jobs})
        focused = self.jobs(providers=['anime-sama'], cases=['jjk-season2-22'], scraper_ids=['anime-sama'])
        self.assertEqual({'anime-sama'}, {j['scraper_id'] for j in focused})
        self.assertEqual({'tv','mobile'}, {j['runtime'] for j in focused})

    def test_shared_recovery_inventory_covers_each_enabled_target_without_normal_lookup_expectations(self):
        enabled = {key for key, target in self.endpoints['episodeMapping']['targets'].items() if target != 'native'}
        focused = self.jobs(integrations=['episode-' + key for key in enabled if key != 'custom'] + ['custom-episode-mapping'])
        self.assertEqual(2 * len(enabled), len(focused))
        self.assertTrue(all(j['episode_reference'] for j in focused))
        self.assertEqual({'direct'}, {j['episode_reference']['backend'] for j in focused if j['needs_key']})
        ordinary = self.jobs(cases=['jjk-primary-numbering', 'jjk-backup-numbering'])
        self.assertTrue(all(not j['episode_reference'] for j in ordinary if not j['helper']),
                        'A working original backup must not be flagged for skipping optional primary recovery')
        smoke = audit.make_jobs(self.registry, self.endpoints, self.manifest, 'smoke', 'both', integrations=['episode-vidzy'])
        self.assertEqual(2, len(smoke), 'An explicitly selected integration includes its owned deep reference')

    def test_backend_mapping_expectation_rejects_a_different_backend(self):
        expected = {'backend': 'vidzy', 'from': {'season': 1, 'episode': 25}, 'to': {'season': 2, 'episode': 1}}
        summary = {'sources': 1, 'resolver_events': [{'stage': 'episode-mapping', 'data': expected}]}
        self.assertEqual(('pass', []), audit.classify(summary, [], [], set(), expected))
        summary['resolver_events'][0]['data'] = {**expected, 'backend': 'primary'}
        self.assertIn('episode-mapping-differs', audit.classify(summary, [], [], set(), expected)[1])

    def test_shared_case_uses_provider_owned_episode_expectations(self):
        case=next(c for c in self.registry['cases'] if c['id']=='jjk-season2-22')
        backend={'backend':'primary','from':{'season':2,'episode':22},'to':{'season':2,'episode':22}}
        source={'group':'/catalogue/jujutsu-kaisen/saison2/','index':21}
        case.update(providers=['movix','anime-sama'],episode_reference=backend,episode_references={'anime-sama':source})
        jobs=self.jobs(cases=[case['id']])
        root=[j for j in jobs if j['provider']=='movix' and not j['helper']];anime=[j for j in jobs if j['filename'].startswith('plugins/anime-sama-plus/') and not j['helper']]
        self.assertEqual(2,len(root));self.assertEqual(12,len(anime))
        self.assertTrue(all(j['episode_reference']==backend for j in root))
        self.assertTrue(all(j['episode_reference']==source for j in anime))
        summary={'sources':1,'resolver_events':[{'stage':'anime-episode','data':{'refs':[{'path':source['group']+'vostfr/','index':21}]}}]}
        self.assertEqual(('pass',[]),audit.classify(summary,[],[],set(),anime[0]['episode_reference']))
        summary['resolver_events'][0]['data']['refs'][0]['index']=20
        self.assertIn('episode-mapping-differs',audit.classify(summary,[],[],set(),anime[0]['episode_reference'])[1])

    def test_host_filter_avoids_repeating_other_families(self):
        jobs = self.jobs(integrations=['shared-hosts'], hosts=['lulu'])
        self.assertEqual(2, len(jobs))
        self.assertEqual({'lulu'}, {j['value'] for j in jobs})

    def test_every_generated_helper_is_valid_javascript(self):
        import quickjs
        for job in self.jobs():
            if job['helper']:
                quickjs.Context().eval('(' + audit.entry(job['helper'], job['value']) + ')')

    def test_helper_does_not_replace_production_bundle(self):
        sys.path.insert(0, str(ROOT / 'scripts'))
        from quickjs_check import helper_bundle
        provider = ROOT / 'plugins/sources-fr-plus/providers/movix.js'
        before = provider.read_bytes()
        changed = helper_bundle(provider, audit.entry('backup', None))
        self.assertIn('return backupMovix({},ctx)', changed)
        self.assertEqual(before, provider.read_bytes())
        self.assertNotEqual(changed.encode(), before)

    def classify(self, sources=1, **kwargs):
        summary = dict(sources=sources, filtered_sources=0, http_failures=[], resolver_events=[])
        summary.update(kwargs)
        return audit.classify(summary, [{'ok': True}], [{'ok': True, 'tracks': []}], set())

    def test_healthy_sample_is_not_an_empty_pass(self):
        self.assertEqual(('pass', []), self.classify())
        self.assertEqual(('attention', ['empty-result']), self.classify(sources=0))
        self.assertEqual(('attention', ['filtered-only']), self.classify(sources=0, filtered_sources=1))

    def test_anime_mapping_expectation_checks_every_selected_edition(self):
        expected = {'group': '/catalogue/example/saison2/', 'index': 0}
        refs = [{'path': expected['group'] + lang + '/', 'index': 0} for lang in ['vf', 'vostfr']]
        summary = dict(sources=2, resolver_events=[{'stage': 'anime-episode', 'data': {'refs': refs}}])
        self.assertEqual(('pass', []), audit.classify(summary, [{'ok': True}], [{'ok': True}], set(), expected))
        for field, wrong in [('path', '/catalogue/example/saison1/vf/'), ('index', 1)]:
            with self.subTest(field=field):
                summary['resolver_events'][0]['data']['refs'] = [refs[0], {**refs[1], field: wrong}]
                self.assertIn('episode-mapping-differs', audit.classify(summary, [{'ok': True}], [{'ok': True}], set(), expected)[1])

    def test_missing_anime_mapping_evidence_is_not_a_pass(self):
        expected = {'group': '/catalogue/example/saison2/', 'index': 0}
        for events in [[], [{'stage': 'anime-episode', 'data': {'refs': []}}]]:
            with self.subTest(events=events):
                summary = dict(sources=1, resolver_events=events)
                self.assertIn('episode-mapping-differs', audit.classify(summary, [{'ok': True}], [{'ok': True}], set(), expected)[1])

    def test_custom_episode_expectation_rejects_missing_or_different_coordinates(self):
        expected = {'source': 'Custom', 'from': {'season': 2, 'episode': 1}, 'to': {'season': 1, 'episode': 25}}
        event = {'stage': 'episode-mapping', 'data': expected}
        summary = {'sources': 1, 'resolver_events': [event]}
        self.assertEqual(('pass', []), audit.classify(summary, [{'ok': True}], [{'ok': True}], set(), expected))
        for events in [[], [dict(event, data={**expected, 'to': {'season': 1, 'episode': 1}})], [event, event]]:
            summary['resolver_events'] = events
            self.assertIn('episode-mapping-differs', audit.classify(summary, [{'ok': True}], [{'ok': True}], set(), expected)[1])

    def test_successful_fallback_does_not_hide_failed_endpoint(self):
        status, issues = self.classify(http_failures=[{'host': 'example.com', 'status': 503}])
        self.assertEqual('attention', status)
        self.assertIn('upstream-http-failure', issues)

    def test_cloud_tunnel_is_blocked_instead_of_claiming_host_absence(self):
        for sources in [0, 1]:
            summary = dict(sources=sources, http_failures=[{'host':'example.com','status':503,'transport':'cloud-tunnel'}])
            status, issues = audit.classify(summary, [{'ok':True}] if sources else [], [], {'host-not-advertised'})
            self.assertEqual(('blocked', ['environment-transport-failure']), (status, issues))

    def test_live_bridge_marks_only_the_observed_proxy_signature_without_leaking_its_body(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import quickjs_check
        from urllib.error import HTTPError
        body = b'upstream connect error: remote address:envoy://cloudflare_https_tunnel/ diagnostic-private'
        def unavailable(request, **kwargs):
            raise HTTPError(request.full_url, 503, 'Unavailable', {'Content-Type':'text/plain'}, io.BytesIO(body))
        for runtime in ['tv','mobile']:
            with self.subTest(runtime=runtime), patch.object(quickjs_check.urllib.request, 'urlopen', side_effect=unavailable), contextlib_redirect():
                streams, summary = quickjs_check.check(ROOT / 'plugins/sources-fr-plus/providers/movix.js', ['603','movie',None,None],
                                                      live=True, allow_empty=True, runtime=runtime)
            self.assertFalse(streams)
            self.assertTrue(summary['http_failures'])
            self.assertTrue(all(item.get('transport') == 'cloud-tunnel' for item in summary['http_failures']))
            self.assertNotIn('diagnostic-private', json.dumps(audit.safe(summary)))
        for status, text in [(503,'Cloudflare: service unavailable'), (502,body.decode()), (403,body.decode())]:
            self.assertEqual('', quickjs_check.transport_failure(status, text))

    def test_live_redirect_limit_is_distinct_from_an_ordinary_302_and_keeps_failures_visible(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import quickjs_check
        from urllib.error import HTTPError
        reasons = [
            ('The HTTP server returned a redirect error that would lead to an infinite loop. private-detail', True),
            ('Found', False),
        ]
        for runtime in ['tv', 'mobile']:
            for reason, limited in reasons:
                def unavailable(request, **kwargs):
                    raise HTTPError(request.full_url, 302, reason, {}, io.BytesIO(b''))
                with self.subTest(runtime=runtime, limited=limited), patch.object(quickjs_check.urllib.request, 'urlopen', side_effect=unavailable), contextlib_redirect():
                    _, summary = quickjs_check.check(ROOT / 'plugins/sources-fr-plus/providers/movix.js', ['603', 'movie', None, None],
                                                     live=True, allow_empty=True, runtime=runtime)
                self.assertTrue(summary['http_failures'])
                self.assertTrue(all((item.get('transport') == 'redirect-limit') == limited for item in summary['http_failures']))
                self.assertNotIn('private-detail', json.dumps(audit.safe(summary)))
                # Another working stream must not hide this failed alternative.
                status, issues = audit.classify({**summary, 'sources': 1}, [{'ok': True}], [], set())
                self.assertEqual('attention', status)
                self.assertIn('upstream-http-failure', issues)
                self.assertEqual(limited, 'test-client-redirect-limit' in issues)

    def test_origin_change_facts_omit_capabilities_and_redact_private_metadata(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import quickjs_check
        before = 'https://media.example:443/private-capability?token=private-token'
        after = 'https://target.example/other-capability?token=other-token'
        facts = quickjs_check.origin_change(before, after, 200)
        self.assertEqual('media.example', facts['from_host'])
        self.assertEqual('target.example', facts['to_host'])
        self.assertEqual(443, facts['from_port'])
        self.assertFalse(facts['same_path'])
        self.assertFalse(facts['same_query'])
        self.assertNotIn('capability', json.dumps(facts))
        self.assertNotIn('token', json.dumps(facts))
        hidden = quickjs_check.origin_change(before, after, 200, private=True)
        self.assertEqual('[configured-metadata]', hidden['from_host'])
        self.assertEqual('[configured-metadata]', hidden['to_host'])
        self.assertIsNone(hidden['from_port'])
        self.assertIsNone(quickjs_check.origin_change(before, before, 200))
        self.assertIsNone(quickjs_check.origin_change(before, '/relative', 200))

    def test_live_origin_facts_keep_en_origin_rejection_on_both_bridges(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import quickjs_check
        from urllib.response import addinfourl
        def redirected(request, **kwargs):
            response = addinfourl(io.BytesIO(b'{}'), {}, 'https://foreign.example/private?token=not-for-report', 200)
            response.reason = 'OK'
            return response
        for runtime in ['tv', 'mobile']:
            with self.subTest(runtime=runtime), patch.object(quickjs_check.urllib.request, 'urlopen', side_effect=redirected), contextlib_redirect():
                streams, summary = quickjs_check.check(ROOT / 'plugins/sources-en/providers/sources-en.js', ['372058', 'movie', None, None],
                                                      metadata_key='fixture', live=True, allow_empty=True, runtime=runtime,
                                                      scraper_id='repo:sources-en-anipm', provider_settings={'diagnostics': True})
            self.assertFalse(streams, 'Reporting must not accept an untrusted final origin')
            self.assertEqual(1, summary['requests'], 'Reporting adds no requests')
            self.assertEqual('foreign.example', summary['http_origin_changes'][0]['to_host'])
            self.assertFalse(summary['http_origin_changes'][0]['hls'])
            self.assertNotIn('not-for-report', json.dumps(audit.safe(summary)))

    def test_anime_benchmark_runs_both_real_wrappers_with_fixture_transport(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import benchmark_anime
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'benchmark.json'
            argv = ['benchmark_anime.py','--episodes','1','--repeats','1','--output',str(output)]
            # This unit checks harness transport, not compatibility with whatever
            # presentation happened to be committed before the working tree.
            original_git = benchmark_anime.subprocess.check_output
            def same_bundle(command, **kwargs):
                if command[:2] == ['git', 'show']:
                    return (ROOT / 'plugins/anime-sama-plus/providers/anime-sama.js').read_bytes()
                return original_git(command, **kwargs)
            with patch.object(sys, 'argv', argv), patch.object(benchmark_anime.subprocess, 'check_output', side_effect=same_bundle), contextlib_redirect():
                self.assertEqual(0, benchmark_anime.main())
            report = audit.read(output)
            self.assertFalse(report['physical_android_tested'])
            self.assertEqual(['tv','mobile'], [r['runtime'] for r in report['results']])
            self.assertTrue(all(r['playback_data_identical'] for r in report['results']))
            self.assertEqual([8,10], [r['samples']['after'][0]['sources'] for r in report['results']])

    def test_anime_benchmark_rejects_equal_counts_with_changed_playback_headers(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import benchmark_anime
        original = [{'url':'https://cdn.example/file.mp4','headers':{'Referer':'https://player.example/'}} for _ in range(8)]
        changed = [{**s,'headers':{'Referer':'https://wrong.example/'}} for s in original]
        summary = {'requests':1,'resolver_events':[{'stage':'anime-selection','data':{'remaining':0,'stop':'candidates-exhausted'}}]}
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'benchmark.json'
            argv = ['benchmark_anime.py','--runtime','tv','--episodes','1','--repeats','1','--output',str(output)]
            with patch.object(sys, 'argv', argv), patch.object(benchmark_anime, 'check', side_effect=[(original,summary),(changed,summary)]), contextlib_redirect():
                with self.assertRaisesRegex(AssertionError, 'Playback data'):
                    benchmark_anime.main()
            self.assertFalse(output.exists(), 'A faster but changed result must not produce a successful benchmark report')

    def test_mobile_live_bridge_overlaps_six_hosts_and_settles_on_the_interpreter_thread(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import benchmark_anime
            from quickjs_check import check
        barrier, lock, arrivals = threading.Barrier(6), threading.Lock(), []
        def response(request, **kwargs):
            if '/embed-' in request.full_url:
                with lock:
                    arrivals.append(request.full_url)
                    first_wave = len(arrivals) <= 6
                if first_wave:
                    barrier.wait(timeout=5)  # Deadlock guard, not a speed assertion.
            return benchmark_anime.response(request, 1)
        with patch('urllib.request.urlopen', side_effect=response), contextlib_redirect():
            streams, summary = check(ROOT / 'plugins/anime-sama-plus/providers/anime-sama.js',
                                     ['95479', 'tv', 1, 1], live=True, runtime='mobile')
        self.assertEqual(10, len(streams))
        self.assertEqual('concurrent', summary['native_http_mode'])
        self.assertEqual(0, summary['pending_native_timers'])
        self.assertFalse(barrier.broken)
        selection = [e['data'] for e in summary['resolver_events'] if e['stage'] == 'anime-selection'][0]
        self.assertEqual(6, selection['hostWorkers'])
        self.assertEqual(0, selection['hostBudgetStops'])

    def test_native_report_hashes_the_loaded_snapshot_if_a_build_changes_the_file_during_lookup(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import benchmark_anime
            from quickjs_check import check
        original = (ROOT / 'plugins/anime-sama-plus/providers/anime-sama.js').read_bytes()
        with tempfile.TemporaryDirectory() as temporary:
            provider = Path(temporary) / 'anime-sama.js'
            provider.write_bytes(original)
            changed = []
            def response(request, **kwargs):
                if not changed:
                    changed.append(True)
                    provider.write_text('This file was rebuilt after the source was loaded.')
                return benchmark_anime.response(request, 1)
            with patch('urllib.request.urlopen', side_effect=response), contextlib_redirect():
                streams, summary = check(provider, ['95479', 'tv', 1, 1], live=True, runtime='mobile', concurrent_http=False)
            self.assertEqual(10, len(streams))
            self.assertEqual(hashlib.sha256(original).hexdigest(), summary['bundle_sha256'])
            self.assertNotEqual(hashlib.sha256(provider.read_bytes()).hexdigest(), summary['bundle_sha256'])

    def test_installed_anime_entries_combine_native_evidence_without_duplicate_mapping_events(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import benchmark_anime
            from anime_entries import check_entries
        with tempfile.TemporaryDirectory() as temporary, patch('urllib.request.urlopen', side_effect=lambda request, **kw: benchmark_anime.response(request, 1)):
            streams, summary = check_entries(['95479', 'tv', 1, 1], 'mobile', Path(temporary))
        self.assertEqual(10, len(streams))
        self.assertEqual(6, len(summary['entries']))
        self.assertTrue(summary['entry_evidence_complete'])
        self.assertTrue(summary['partition_complete'])
        self.assertIsNotNone(summary['first_result_seconds'])
        self.assertEqual(1, sum(e['stage'] == 'anime-source' for e in summary['resolver_events']))
        self.assertEqual(1, sum(e['stage'] == 'anime-episode' for e in summary['resolver_events']))
        self.assertEqual(sorted(s['name'].lower() for s in streams), [s['name'].lower() for s in streams])

    def test_one_failed_entry_retains_other_results_but_cannot_certify_complete_coverage(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import anime_entries
        scopes = self.endpoints['animeSama']['hostEntries']
        def fake_check(*args, scraper_id, **kwargs):
            if scraper_id == 'anime-sama':
                raise RuntimeError('Native entry timeout')
            count = 0 if scopes[scraper_id] == 'voe' else 2
            return [{'name':f'14.001. {scraper_id} {i}'} for i in range(count)], {
                'entry_id':scraper_id, 'requests':1, 'sources':count, 'resolver_events':[
                    {'stage':'anime-selection','data':{'scope':scopes[scraper_id], 'discovered':10,
                     'published':count, 'attempted':count, 'remaining':0, 'stop':'candidates-exhausted'}}]}
        with tempfile.TemporaryDirectory() as temporary, patch.object(anime_entries, 'check', side_effect=fake_check):
            streams, summary = anime_entries.check_entries(['95479','tv',2,22], 'mobile', Path(temporary))
        self.assertEqual(8, len(streams))
        self.assertFalse(summary['entry_evidence_complete'])
        self.assertFalse(summary['partition_complete'])
        self.assertEqual('RuntimeError', summary['entries'][0]['error_type'])

    def test_equal_candidate_totals_cannot_hide_a_misrouted_entry(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import anime_entries
        scopes = self.endpoints['animeSama']['hostEntries']
        def fake_check(*args, scraper_id, **kwargs):
            count = 0 if scopes[scraper_id] == 'voe' else 2
            scope = 'smoothpre' if scraper_id == 'anime-sama' else scopes[scraper_id]
            return [], {'entry_id':scraper_id,'requests':1,'resolver_events':[
                {'stage':'anime-selection','data':{'scope':scope,'discovered':10,
                 'published':count,'attempted':count,'remaining':0,'stop':'candidates-exhausted'}}]}
        with tempfile.TemporaryDirectory() as temporary, patch.object(anime_entries, 'check', side_effect=fake_check):
            _, summary = anime_entries.check_entries(['95479','tv',2,22], 'mobile', Path(temporary))
        self.assertEqual(10, summary['resolver_events'][-1]['data']['published'])
        self.assertFalse(summary['entry_evidence_complete'])
        self.assertFalse(summary['partition_complete'])

    def test_playable_alternative_does_not_hide_failed_host_or_exhausted_budget(self):
        status, issues = self.classify(resolver_events=[
            {'stage':'host-result','data':{'family':'lulu','sources':0}},
            {'stage':'selection','data':{'failed':1,'stop':'request-budget'}},
        ])
        self.assertEqual('attention', status)
        self.assertEqual({'resolver-returned-no-media','candidate-failure','lookup-budget'},set(issues))

    def test_inline_link_api_failure_is_not_hidden_by_a_playable_host(self):
        status, issues=self.classify(resolver_events=[{'stage':'anime-link-unavailable','data':{'reason':'expired'}}])
        self.assertEqual(('attention',['candidate-failure']),(status,issues))

    def test_rejected_identity_pending_or_gated_source_needs_review(self):
        for stage, issue in [('source-rejected', 'identity-rejected'), ('upstream-pending', 'upstream-pending'), ('host-unavailable', 'unavailable-or-gated-source')]:
            status, issues = self.classify(resolver_events=[{'stage': stage, 'data': {}}])
            self.assertEqual('attention', status)
            self.assertIn(issue, issues)

    def test_media_caption_and_unsupported_dash_failures_not_hidden(self):
        summary = dict(sources=1)
        status, issues = audit.classify(summary, [{'ok': False, 'reason': 'DASH playback probe is not implemented'}], [{'ok': False}], set())
        self.assertEqual('attention', status)
        self.assertIn('dash-probe-unimplemented', issues)
        self.assertIn('subtitle-check-failed', issues)

    def test_absent_host_is_untested_and_cannot_count_as_healthy(self):
        status, issues = audit.classify(dict(sources=0), [], [], {'host-not-advertised'})
        self.assertEqual('not-tested', status)
        self.assertNotIn('empty-result', issues)
        coverage = audit.coverage({'results': []}, self.endpoints)
        self.assertTrue(all(v['status'] == 'not-tested-live' for v in coverage.values()))

    def test_diagnostics_classify_without_copying_raw_error(self):
        log = audit.DiagnosticLog(io.StringIO())
        log.write('HTTP invalid response schema https://example.com/player/signed?token=private')
        log.write('Browser challenge-required')
        self.assertEqual({'parser-or-schema', 'browser-challenge'}, log.codes)

    def test_successful_json_metadata_request_is_not_a_parser_failure(self):
        log = audit.DiagnosticLog(io.StringIO())
        log.write('HTTP 200 catalog.example/meta/series/tmdb:123.json (0.5s)')
        self.assertEqual(set(), log.codes)
        log.write('JS JSON parser failed')
        self.assertEqual({'parser-or-schema'}, log.codes)

    def test_zero_invalid_selection_count_is_not_a_parser_failure(self):
        log = audit.DiagnosticLog(io.StringIO())
        log.write('[provider 1.0] {"stage":"selection","data":{"invalid":0,"duplicateResults":0}}')
        self.assertEqual(set(), log.codes)

    def test_anime_verifier_flags_a_playable_subset_after_budget_exhaustion(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            from verify_anime import selection_issues
        row = {'sources': 4, 'resolver_events': [{'stage': 'anime-selection', 'data':
               {'published': 8, 'attempted': 7, 'remaining': 1, 'stop': 'time-budget'}}]}
        self.assertEqual(['lookup-budget', 'candidate-coverage-incomplete'], selection_issues(row))
        row['resolver_events'][0]['data'] = {'published': 8, 'attempted': 8, 'remaining': 0, 'stop': 'candidates-exhausted'}
        self.assertEqual([], selection_issues(row))

    def test_anime_verifier_requires_complete_consistent_selection_evidence(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            from verify_anime import selection_issues
        self.assertEqual(['selection-evidence-missing'], selection_issues({'sources': 1}))
        for data in [{'published': 8, 'attempted': 7, 'remaining': 0}, {'published': 8, 'attempted': 8, 'remaining': '0'}]:
            self.assertEqual(['selection-evidence-invalid'], selection_issues({'resolver_events': [{'stage': 'anime-selection', 'data': data}]}))

    def test_anime_host_budget_is_reported_even_with_all_candidates_visited_and_playable_links(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            from verify_anime import selection_issues
        row = {'sources': 3, 'resolver_events': [{'stage': 'anime-selection', 'data':
               {'published': 4, 'attempted': 4, 'remaining': 0, 'stop': 'host-budget', 'hostBudgetStops': 1}}]}
        self.assertEqual(['host-budget'], selection_issues(row))
        self.assertEqual(('attention', ['host-budget']), audit.classify(row, [], [], set()))
        row['resolver_events'][0]['data']['stop'] = 'request-budget'
        self.assertEqual(['lookup-budget', 'host-budget'], selection_issues(row))
        self.assertEqual(('attention', ['host-budget', 'lookup-budget']), audit.classify(row, [], [], set()))

    def test_an_empty_host_entry_is_unadvertised_only_after_successful_inventory_discovery(self):
        events = [{'stage':'anime-selection','data':{'scope':'voe','published':0,'discovered':8}}]
        self.assertEqual(('not-tested', ['host-not-advertised']), self.classify(sources=0, resolver_events=events))
        events[0]['data']['published'] = 2
        self.assertEqual(('attention', ['empty-result']), self.classify(sources=0, resolver_events=events))
        events[0]['data'].update(published=0, discovered=0)
        self.assertEqual(('attention', ['empty-result']), self.classify(sources=0, resolver_events=events))

    def test_anime_verifier_main_cannot_pass_when_one_host_remains(self):
        with patch.object(sys, 'path', [str(ROOT / 'scripts'), *sys.path]):
            import verify_anime
        stream = {'name': 'Anime-Sama / Voe | VF', 'source': 'Voe', 'size': 'Voe', 'language': 'VF', 'version': 'VF', 'format': 'mp4'}
        row = {'sources': 1, 'runtime': 'tv', 'entry_evidence_complete': True, 'partition_complete': True, 'resolver_events': [{'stage': 'anime-selection', 'data':
               {'published': 2, 'attempted': 1, 'remaining': 1, 'stop': 'time-budget'}}]}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / 'plugins/anime-sama-plus/manifest.json'
            manifest.parent.mkdir(parents=True)
            manifest.write_text('{"version":"test"}')
            report = root / 'verification.json'
            argv = ['verify_anime.py', '--runtime', 'tv', '--case', 'suzume', '--report', str(report)]
            with patch.object(verify_anime, 'ROOT', root), patch.object(sys, 'argv', argv), \
                    patch.object(verify_anime, 'check_entries', return_value=([stream], row)), \
                    patch.object(verify_anime, 'probe_media', return_value={'ok': True}), \
                    patch.object(verify_anime, 'probe_subtitles', return_value={'ok': True}), contextlib_redirect():
                self.assertEqual(1, verify_anime.main())
            self.assertEqual(['lookup-budget', 'candidate-coverage-incomplete'], audit.read(report)['failures'][0]['issues'])

    def test_report_redacts_credentials_paths_and_headers_recursively(self):
        result = audit.safe({'url': 'https://user:pass@cdn.example/private/file?token=secret', 'headers': {'Cookie': 'private'},
                             'nested': [{'api_key': 'private', 'note': 'See https://host.example/grant/secret?sig=private'}]})
        text = json.dumps(result)
        for secret in ['secret', 'private', 'user:', 'pass@', 'Cookie', 'headers', 'api_key', 'token=']:
            self.assertNotIn(secret, text)
        self.assertEqual('https://cdn.example', result['url'])

    def test_baseline_changes_are_observations(self):
        before = {'results': [{'id': 'same', 'discovery': {'sources': 2, 'languages': ['VF', 'VOSTFR']}}]}
        now = {'results': [{'id': 'same', 'discovery': {'sources': 1, 'languages': ['MULTI']}}]}
        changes = audit.compare(now, before)
        self.assertEqual({'sources', 'languages'}, {c['field'] for c in changes})
        self.assertNotIn('failures', now)

    def run_main(self, directory, *extra):
        args = ['audit.py', '--skip-offline', '--runtime', 'tv', '--case', 'matrix', '--output', str(directory), *extra]
        with patch.object(sys, 'argv', args), contextlib_redirect():
            return audit.main()

    def test_configured_anime_case_runs_every_installed_entry_on_both_runtimes(self):
        jobs=self.jobs(cases=['hxh-anime-72'], providers=['anime-sama'])
        self.assertEqual(len([j for j in jobs if j['integration']=='production']),12)
        self.assertEqual(len({j['scraper_id'] for j in jobs}),6)
        self.assertTrue(all(j['input_metadata'] and j['needs_key'] for j in jobs))

    def test_configured_input_plan_never_persists_runtime_manifest(self):
        with patch.dict(os.environ, {'NUVIO_AIOMETADATA_MANIFEST_URL':'https://input.example/private-account-marker/manifest.json'}):
            jobs = self.jobs(cases=['hxh-primary-72'])
            self.assertTrue(jobs)
            self.assertTrue(all(j['input_metadata'] and j['needs_key'] for j in jobs))
            self.assertNotIn('private-account-marker', json.dumps(jobs))

    def test_missing_input_setting_is_reported_as_blocked_without_worker(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {'NUVIO_AIOMETADATA_MANIFEST_URL':''}), patch.object(audit.subprocess,'run') as worker:
            output = Path(tmp) / 'audit'
            args = ['audit.py','--skip-offline','--runtime','tv','--case','hxh-primary-72','--provider','movix','--output',str(output)]
            with patch.object(sys,'argv',args), contextlib_redirect():
                code = audit.main()
            report=audit.read(output/'report.json')
            self.assertEqual(code,1)
            self.assertEqual(report['results'][0]['issues'],['input-metadata-setting-missing'])
            worker.assert_not_called()

    def test_missing_key_is_blocked_with_report_and_nonzero_exit(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {'NUVIO_TMDB_API_KEY': ''}):
            output = Path(tmp) / 'audit'
            code = self.run_main(output, '--provider', 'yablom')
            report = audit.read(output / 'report.json')
            self.assertEqual(1, code)
            self.assertEqual('blocked', report['results'][0]['status'])
            self.assertEqual('needs-review', report['state'])

    def test_timeout_preserves_checkpoint_and_does_not_pass(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(audit.subprocess, 'run', side_effect=subprocess.TimeoutExpired('worker', 1)):
            output = Path(tmp) / 'audit'
            code = self.run_main(output, '--provider', 'movix')
            report = audit.read(output / 'report.json')
            self.assertEqual(1, code)
            self.assertEqual('not-tested', report['results'][0]['status'])
            self.assertEqual(['probe-timeout'], report['results'][0]['issues'])
            self.assertFalse(list(output.glob('*.job.json')))

    def test_worker_failure_cannot_disappear_from_report(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(audit.subprocess, 'run', return_value=types.SimpleNamespace(returncode=1)):
            output = Path(tmp) / 'audit'
            self.assertEqual(1, self.run_main(output, '--provider', 'movix'))
            self.assertEqual('error', audit.read(output / 'report.json')['results'][0]['status'])

    def test_offline_failure_blocks_live_and_preserves_all_planned_checks(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(audit.subprocess, 'run', return_value=types.SimpleNamespace(returncode=1)) as run:
            output = Path(tmp) / 'audit'
            args = ['audit.py', '--provider', 'movix', '--case', 'matrix', '--output', str(output)]
            with patch.object(sys, 'argv', args), contextlib_redirect():
                self.assertEqual(1, audit.main())
            report = audit.read(output / 'report.json')
            self.assertEqual('offline-failed', report['state'])
            self.assertEqual(3, run.call_count)
            self.assertEqual(2, len(report['results']))
            self.assertTrue(all(r['status'] == 'not-tested' for r in report['results']))
            self.assertIn('node=fail', (output / 'report.md').read_text())

    def test_exhausted_audit_budget_keeps_unfinished_checks_explicit(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(audit.time, 'monotonic', side_effect=[0, 2]), patch.object(audit.subprocess, 'run') as run:
            output = Path(tmp) / 'audit'
            self.assertEqual(1, self.run_main(output, '--provider', 'movix', '--max-seconds', '1'))
            report = audit.read(output / 'report.json')
            self.assertEqual(['audit-budget-exhausted'], report['results'][0]['issues'])
            run.assert_not_called()

    def test_partial_report_and_public_files_omit_private_log_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            report = dict(state='running', version='test', plan=[{'id':'pending'}], offline=[], results=[])
            (output / 'raw.private.log').write_text('secret caption and signed media')
            audit.save(report, output, self.endpoints)
            self.assertEqual('running', audit.read(output / 'report.json')['state'])
            self.assertIn('0/1', (output / 'report.md').read_text())
            for name in ['report.json','report.md']:
                self.assertNotIn('secret caption', (output / name).read_text())
            self.assertFalse(list(output.glob('*.tmp')))


def contextlib_redirect():
    from contextlib import redirect_stdout
    return redirect_stdout(io.StringIO())


if __name__ == '__main__':
    unittest.main()
