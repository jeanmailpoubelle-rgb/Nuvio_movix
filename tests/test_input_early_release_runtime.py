"""Official-ID date recovery in the shipped bundle and literal phone/TV bridges."""
import contextlib,io,json,pathlib,sys,tempfile,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
import quickjs_check as q
class EarlyReleaseRuntimeTests(unittest.TestCase):
    def test_official_translations_recover_each_episode_on_both_wrappers(self):
        fixture=json.loads((q.ROOT/'tests/fixtures/xperience-early-release.json').read_text())
        for runtime in ['mobile','tv']:
            for episode in [1,2]:
                entry='''async function getStreams(id,type,season,episode){
const InputMetadata=globalThis.__testInput,f=FIXTURE,state=InputMetadata.select(f.source,InputMetadata.identity(f.source,f.ids),season,episode,'https://input.example',{adapter:'xperience',provider:'auto'});
const mapped=await InputMetadata.resolve(state,f.target,'nuvio-catalog',{
 officialTvdbDateProof:true,findTvdb:async()=>({tv_episode_results:f.find[episode-1].results}),episodeDetails:async()=>f.details[episode-1]});
if(mapped.season!==season||mapped.episode!==episode||mapped.basis!=='tvdb-official-id-and-translated-titles/early-release')throw Error('Incorrect mapping');
return [{url:'https://cdn.example/verified.mp4',type:'mp4',headers:{},name:mapped.basis}];}'''.replace('FIXTURE',json.dumps(fixture))
                with tempfile.TemporaryDirectory() as directory:
                    bundle=pathlib.Path(directory)/'anime-sama.js';bundle.write_text(q.helper_bundle(q.ROOT/'plugins/anime-sama-plus/providers/anime-sama.js',entry).replace('return require("src/anime-sama/native.js");','globalThis.__testInput=require("src/input-metadata.js");return require("src/anime-sama/native.js");'))
                    with contextlib.redirect_stdout(io.StringIO()):
                        # Live mode skips unrelated fixture-count assertions; all IO here is in-memory.
                        result,summary=q.check(bundle,['324502','tv',1,episode],runtime=runtime,live=True,log_sink=io.StringIO())
                self.assertEqual(len(result),1);self.assertEqual(summary['requests'],0)
