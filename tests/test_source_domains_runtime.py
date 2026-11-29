"""Domain overrides/reset through the actual generated phone and TV bridges."""
import io,json,pathlib,sys,unittest,base64
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
import quickjs_check as q
class Response(io.BytesIO):
    status=200
    reason='OK'
    def __init__(self,url,body):
        self.url=url;self.headers={'Content-Type':'text/html'}
        super().__init__((json.dumps(body) if isinstance(body,(dict,list)) else body).encode())
class SourceDomainsRuntimeTests(unittest.TestCase):
    def test_frembed_override_and_domain_reset_keep_runtime_headers_consistent(self):
        for runtime in ['mobile','tv']:
            for track in ['providers','plugins/sources-fr-plus/providers']:
                for reset in [False,True]:
                    base='https://frembed.rest' if reset else 'https://replacement.example';calls=[]
                    def fetch(req,*args,**kwargs):
                        calls.append(req.full_url);self.assertTrue(req.full_url.startswith(base+'/api/films?'))
                        self.assertEqual(req.get_header('Referer'),base+'/films?id=603')
                        return Response(req.full_url,{'tmdb':603,'links':[{'url':'https://cdn.example/movie.mp4','lang':'vf'}]})
                    settings={'episodeMetadataSource':'native','frembedBaseUrl':'https://replacement.example','sourceDomainsDefault':reset,'aiometadataSavedManifestUrl':'https://aio.example/private/manifest.json','xperienceManifestUrl':'https://xp.example/private/manifest.json'}
                    before=json.dumps(settings)
                    with patch('urllib.request.urlopen',side_effect=fetch):
                        rows,summary=q.check(q.ROOT/track/'frembed-hosts.js',['603','movie',None,None],runtime=runtime,live=True,provider_settings=settings,log_sink=io.StringIO())
                    self.assertEqual(len(rows),1);self.assertEqual(len(calls),1);self.assertEqual(json.dumps(settings),before)
    def test_anime_selected_source_obeys_override_and_reset_on_both_wrappers(self):
        payload={'v':1,'track':'vostfr','refs':[{'path':'/catalogue/example/saison1/vostfr/','index':0,'language':'vostfr'}]}
        identifier='as:ep:'+base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip('=')
        for runtime in ['mobile','tv']:
            for reset in [False,True]:
                base='https://anime-sama.to' if reset else 'https://replacement.example';calls=[]
                def fetch(req,*args,**kwargs):
                    url=req.full_url;calls.append(url)
                    if url.startswith(base+'/catalogue/'):
                        return Response(url,'<script>var eps1=["lien:1"];var epsJeton="fixture-token";var epsMeta={"1":["uqload.to"]};</script>')
                    if url.startswith(base+'/api/lien.php?'):return Response(url,{'u':'https://uqload.to/embed-example.html'})
                    if url=='https://uqload.to/embed-example.html':return Response(url,'sources: ["https://cdn.example/anime.m3u8"]')
                    if url=='https://cdn.example/anime.m3u8':return Response(url,'#EXTM3U\n#EXTINF:10,\nsegment.ts')
                    raise AssertionError('Unexpected endpoint')
                with patch('urllib.request.urlopen',side_effect=fetch):
                    rows,_=q.check(q.ROOT/'plugins/anime-sama-plus/providers/anime-sama.js',[identifier,'tv',1,1],runtime=runtime,live=True,scraper_id='repo:anime-sama-uqload',provider_settings={'episodeMetadataSource':'native','animeSamaBaseUrl':'https://replacement.example','sourceDomainsDefault':reset},log_sink=io.StringIO())
                self.assertEqual(len(rows),1);self.assertEqual(calls[0],base+'/catalogue/example/saison1/vostfr/')
