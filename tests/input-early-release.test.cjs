const {test}=require('node:test'),assert=require('node:assert/strict');
const Input=require('../src/input-metadata');
function fixture(n=1,base='tt43691353',provider='auto') {
  const names=['La Classe légendaire','Un premier pas pour le forgeron'],english=['Legendary Class','First Step Towards Being a Blacksmith'];
  const tvdb=[11823655,12004882],official=[7348088,7874232];
  const meta={id:base,imdb_id:'tt43691353',videos:names.map((name,i)=>({id:`${base}:1:${i+1}`,season:1,episode:i+1,name,released:i?'2026-10-04T14:30:00Z':'2026-09-27T14:30:00Z',thumbnail:`https://artworks.thetvdb.com/banners/series/478752/episodes/${tvdb[i]}.jpg`}))};
  const target={id:'tt43691353',videos:meta.videos.map((v,i)=>({...v,id:`tt43691353:1:${i+1}`,name:english[i],thumbnail:undefined,released:i?'2026-10-09':'2026-10-02'}))};
  const state=Input.select(meta,Input.identity(meta,{tmdbId:'324502',imdbId:'tt43691353'}),1,n,'https://input.example',{adapter:'xperience',provider});
  const details={id:official[n-1],show_id:324502,season_number:1,episode_number:n,name:english[n-1],air_date:target.videos[n-1].released,external_ids:{tvdb_id:tvdb[n-1]},translations:{translations:[{data:{name:names[n-1]}}]}};
  const found={id:details.id,show_id:324502,season_number:1,episode_number:n};let calls=0;
  const io={officialTvdbDateProof:true,findTvdb:async()=>({tv_episode_results:[found]}),episodeDetails:async(s,e)=>{calls++;assert.deepEqual([s,e],[1,n]);return details;}};
  return {state,target,details,found,io,calls:()=>calls};
}
test('Anime-Sama opt-in verifies Overgeared early release through official IDs and translated names',async()=>{
  for(const n of [1,2])for(const base of ['tt43691353','tmdb:324502'])for(const provider of ['auto','tvdb']) {
    const f=fixture(n,base,provider),mapped=await Input.resolve(f.state,f.target,'nuvio-catalog',f.io);
    assert.deepEqual([mapped.season,mapped.episode],[1,n]);assert.equal(mapped.basis,'tvdb-official-id-and-translated-titles/early-release');assert.equal(f.calls(),1);
  }
});
test('healthy dates and explicit AIO IDs keep the existing fast path; opt-out keeps date rejection',async()=>{
  let f=fixture();await assert.rejects(Input.resolve(f.state,f.target,'nuvio-catalog',{...f.io,officialTvdbDateProof:false}),{code:'INPUT_METADATA_EPISODE_DATE_CONFLICT'});assert.equal(f.calls(),0);
  f=fixture();f.state.video.released=f.target.videos[0].released;
  assert.equal((await Input.resolve(f.state,f.target,'nuvio-catalog',f.io)).basis,'tvdb-episode-id');assert.equal(f.calls(),0);
  f=fixture();delete f.state.adapter;f.state.video._tvdbEpisodeId=11823655;
  assert.equal((await Input.resolve(f.state,f.target,'nuvio-catalog',f.io)).basis,'tvdb-episode-id');assert.equal(f.calls(),0);
});
test('official episode contradictions remain failures',async()=>{
  for(const patch of [{id:999},{show_id:999},{season_number:2},{episode_number:2},{air_date:'invalid'},{external_ids:{tvdb_id:999}}]) {
    const f=fixture();await assert.rejects(Input.resolve(f.state,f.target,'nuvio-catalog',{...f.io,episodeDetails:async()=>({...f.details,...patch})}),{code:'INPUT_METADATA_OFFICIAL_EPISODE_CONFLICT'});
  }
});
test('missing or weak proof, duplicates and mismatched stream coordinates never authorize a date mismatch',async()=>{
  const changes=[
    f=>delete f.details.external_ids,
    f=>f.details.translations={translations:[]},
    f=>f.details.name='Unrelated episode',
    f=>f.state.video.name='Episode 1',
    f=>f.state.video.id='tt43691353:2:1',
    f=>f.target.videos[0].id='tt43691353:2:1',
    f=>f.state.video.released='2026-10-06',
    f=>f.details.air_date='2026-10-05',
    f=>f.state.meta.videos.push({...f.state.video,season:2,episode:1}),
    f=>f.state.meta.videos[1].thumbnail=f.state.video.thumbnail,
    f=>f.state.meta.videos[1].released=f.state.video.released,
    f=>f.state.meta.videos[1].name=f.state.video.name,
    f=>f.target.videos[1].name=f.target.videos[0].name,
    f=>f.target.videos[1].released=f.target.videos[0].released,
  ];
  for(const change of changes){const f=fixture();change(f);await assert.rejects(Input.resolve(f.state,f.target,'nuvio-catalog',f.io));}
});
test('foreign or empty official find and failed details cannot become an early-release match',async()=>{
  for(const rows of [[],[{id:999,show_id:999,season_number:1,episode_number:1}]]) {
    const f=fixture();await assert.rejects(Input.resolve(f.state,f.target,'nuvio-catalog',{...f.io,findTvdb:async()=>({tv_episode_results:rows})}));assert.equal(f.calls(),0);
  }
  const f=fixture();await assert.rejects(Input.resolve(f.state,f.target,'nuvio-catalog',{...f.io,episodeDetails:async()=>{throw Error('offline');}}),/offline/);
});
