# Overall maintenance — 17 December2026

Frembed moved from `.rest` to **`frembed.cv`**. The old origin redirects but
retains the old Referer, causing JSON403 `Invalid Referer` responses. Direct
current-origin requests return the correct TMDB identity/inventory for Matrix,
The Dark Knight and The Office S1E1. The initial32 Frembed checks return no
sources, so this is a confirmed address/header regression.

## Initial full audit

[Deep run49975232619](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/49975232619)
completes13 shards and successfully merges **584 probes:66 pass /364 attention /
154 not tested**, with **172 returning sources**. The audited revision is
`9ddff90`; the previous full run had48 pass /378 attention /158 not tested and178
returning sources. These are separate live observations, not a measured speed
improvement. The pre-repair Frembed failures stay in this snapshot.

An attention row can return working media while an advertised sibling fails.
A not-tested row means the selected host was not advertised, not a passing
resolver test. Strict source failures and the original website alert keep the
workflow red; coverage merge and the later reviewed preflight pass separately.

| Entry | Pass | Attention | Not tested |
| --- | ---: | ---: | ---: |
| vodix | 0 | 10 | 0 |
| frembed-hosts | 0 | 32 | 0 |
| movix | 0 | 68 | 0 |
| movix-catalogues | 0 | 32 | 30 |
| movix-extra | 0 | 44 | 0 |
| nakios | 0 | 38 | 0 |
| yablom | 11 | 7 | 0 |
| anime-sama | 26 | 26 | 0 |
| anime-sama-smoothpre | 1 | 9 | 42 |
| anime-sama-voe | 4 | 36 | 12 |
| anime-sama-uqload | 24 | 24 | 4 |
| anime-sama-vidmoly | 0 | 0 | 52 |
| anime-sama-other | 0 | 38 | 14 |

Independent native controls cover64 probes (12 pass /38 attention /14 not tested).
EN, input proofs and post-repair checks below are separate inventories.

## Repair and focused checks

**Sources FR1.8.36 / FR+1.9.0-beta.36** use `.cv` for API URLs, Referer and ordinary
premium-grant Origin. Existing source-domain overrides, reset semantics, metadata
slots, episode identity, entry IDs and source ordering are preserved. No extra
healthy-path request, lower quality floor or new host alias is introduced.

The focused workflow now accepts `provider=frembed`, checks the native and mapped
distributions separately and provides the saved metadata configuration to the
mapped checks. Fresh run **49976373285**, source `b844608`, covers30 native and32
FR+ probes. **18 native /20 mapped rows return streams with verified media**;
all rows retain attention flags for failed/gated siblings and filtering. Do not
turn this into a claim that every advertised player works.

Local installed native checks return one Office and two Dark Knight streams on
each runtime; the Matrix candidate is filtered below720p, with an unavailable
alternative. The owned ordinary-premium Matrix helper passes both runtimes. At
additional public coordinates, the Office premium helper returns verified media
on both; the Dark Knight premium helper returns none. These isolated-helper
checks do not establish normal installed-entry dispatch or full film playback.

The repaired shared default also reaches ordinary FR fallback workers. Local
main-FR controls pass Matrix and Office on both runtimes; Dark Knight has no
verified result in that separate sample. Candidate/source availability is not
inferred from a successful API inventory.

## Anime-Sama and Apothecary

The maintained `.tv` homepage responds200 in this workspace, unlike the
Cloudflare challenge observed during the12 December hotfix. The configured
main-entry sweep returns at least one verified media sample in **all52 probes**,
with26 clean passes and26 attention rows for other failed requests/candidates.
This observation does not establish access from every device or network.

The earlier reported **Apothecary Diaries S3E1** selection is retried in focused
run **49976381648**. AIOmetadata and Xperience both map it to reference S1E49 and
then select index0 of Anime-Sama's season3 VF and VOSTFR editions. Explicit TVDB
and native controls agree. This now proves source-reference selection; the
selection-only probe does not test the two host resolvers or physical playback.
No episode-mapping logic or new search dependency is added.

## Sources EN

Each saved metadata adapter confirms19/19 episode mappings. All14 Standard cases
pass discovery/master/video/caption checks with AIOmetadata and with Xperience;
no Standard origin change is recorded in these runs. This does not prove that
the earlier intermittent redirect can never recur.

All five Beta cases remain unavailable. Both `ani.pm` and `anipm.pk` return
`available:false, off:true` for the public Hunter availability control. Keep the
independent Beta entry for possible upstream recovery; no domain rewrite, old
grant reuse, forced audio preference or relaxed origin guard is introduced.

## Vodix and other availability limits

The initial Vodix job receives API403 from `.dog`, `.cash` and the website's
`.ninja` API origin on its GitHub runner. A local8-case native run instead reaches
Vodix but has denials/media/audio failures: one row returns a stream, none pass
all checks. Do not describe this as healthy because public JSON is readable.

A fresh independent local protocol trace uses the maintained headers,16-bit
proof and fresh exchange for a movie and an episode. Both masters and their
immediate repeated reads are valid HLS200; this does not establish one-use grants
or complete media playback. A bounded installed-entry retry returns one stream
in each of four checks: Game of Thrones passes both runtimes, while HP7's
preferred audio remains unverified. Retain the initial failures, avoid speculative
protocol rewrites, and keep fresh grants scoped to a lookup.

All12 Vodix input proofs and all12 Coflix input proofs pass separately. The21-row
generic batch check still exposes absent official TVDB episode identity for the
Cinemeta backup and current source/API availability failures; no guessed mapping.

Yablom's page parser and Zagziv backup remain compatible:11/18 probes pass. The
seven attention rows fail at ShareCloudy with523/network errors after source
selection, rather than at the repaired catalogue parser. The other source/CDN,
VOE test-client redirect-limit and unadvertised-host gaps remain explicit in the
full audit.

## Deployed website review

The new `/api/voltaflux/movie/...` and `/api/voltaflux/tv/...` inventories are
visible in the public frontend and respond with an HLS-shaped discovery object
in the inspected controls. The website has separate verifying/gated playback
routing. Unique coverage, media resolution, audio/quality and overlap with other
sources are unverified; this is **discovery-only**, not a new installed provider.
SwiftFlow stays disabled as requested. Its frontend resolve now sends a stored
`gatePass` and viewer identifier; no such integration is added to our plugins.

Vodix's public discovery/challenge/exchange fields remain compatible. Browser
changes track recently used grants and adjust seek/storyboard paths and image
CORS fallback. These UI changes do not require extra ordinary plugin requests.
The Anime-Sama and download-links services are unchanged after dependency-name
normalization. Player/watch/registry changes and module hashes are manually
reviewed before updating the preflight baseline. No downloaded website code is
executed and no Movix public repository is monitored.

## Verification and release

**536 Node tests /124 Python tests**, both literal runtime suites, six preflight
tests, generated-build and documentation checks pass after the repair. Private
input verification run **49976079411** completes successfully; that metadata
workflow does not claim playback. Android core/lint/assembly pass; the first TV
attempt loses its emulator, and the failed-job rerun passes all10 tests (run49976080370). The app UI
and public APK are unchanged by this engine repair.

Actual scheduled mapping run **49841091176** on16 December completes validation,
regression, publication and legacy-refresh steps. It is12.31 hours old at the
initial preflight, within36 hours. Recent scheduled runs also succeed; unchanged
snapshots remain valid when the validated rows have not changed.

Before the repair, engine15's signature and all9 immutable hashes verify against
the pinned key. Signed **engine16**, source `c98d36c`, delivers the Frembed fix
with the same API2/minApp10 contract. Its signature and all9 remote file hashes
verify. Host0.3.2 receives it through engine updates, without reinstalling an APK.
The public APK matches its recorded SHA256:
`47b91d2201e3009c78f8dc52cc8ca44a5251309aaec26d0c6d2ea9023a6e633f`.

Physical Pixel/Xiaomi playback, cross-network cookies/tokens, ngrok, power/reboot
and battery behaviour remain untested here. FR's720p floor, unknown-quality
labels, full masters and per-family metadata guards remain intact. Private
manifests, keys, signed URLs, cookies, raw player pages and logs are not published.

The [sanitized dated evidence](../../tests/evidence/maintenance-2026-12-17.json)
records immutable source/release hashes, workflows and the separate followups.
Raw local reports and expiring capabilities are not committed.
