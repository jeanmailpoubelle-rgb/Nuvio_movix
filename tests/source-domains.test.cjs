const {test}=require('node:test'),assert=require('node:assert/strict');
const fs=require('node:fs'),vm=require('node:vm');
const D=require('../src/source-domains'),schema=require('../config/source-domains.json');
const credentials={aiometadataSavedManifestUrl:'https://aio.example/private/manifest.json',xperienceManifestUrl:'https://xp.example/private/manifest.json',inputMetadataAdapter:'xperience',inputMetadataProvider:'tvdb',apiKey:'KEEP',sourceMap:'KEEP',version:'vostfr'};
test('domain reset ignores only domain keys and never mutates stored credentials or other settings',()=>{
 for(const family of Object.keys(schema)){
  const settings=Object.freeze({...credentials,...Object.fromEntries(D.definitions(family).map(row=>[row.key,'https://custom.example'])),sourceDomainsDefault:true});
  const result=D.effective(settings,family);
  for(const key of Object.keys(credentials))assert.equal(result[key],credentials[key]);
  for(const row of D.definitions(family)){assert.equal(result[row.key],undefined);assert.equal(settings[row.key],'https://custom.example');}
  const restored=D.effective({...settings,sourceDomainsDefault:false},family);
  for(const row of D.definitions(family))assert.equal(restored[row.key],'https://custom.example');
 }
});
test('defaults mode ignores even malformed dormant overrides; enabled overrides fail closed',()=>{
 for(const bad of ['http://host.example','https://user:secret@host.example','https://host.example/path','https://host.example?key=SECRET','https://host.example/#x','https://127.0.0.1','https://host.example:443','https://host.example\\@other.example',123]){
  assert.throws(()=>D.effective({frembedBaseUrl:bad},'sources-fr'),/SOURCE_DOMAIN_INVALID/);
  assert.equal(D.effective({sourceDomainsDefault:true,frembedBaseUrl:bad},'sources-fr').frembedBaseUrl,undefined);
 }
 assert.equal(D.normalize('  https://API.Example/api/v1/ ',true),'https://api.example/api/v1');
 for(const path of ['/../api','/a/./b','/a%2fb'])assert.throws(()=>D.normalize('https://api.example'+path,true));
});
test('schema exposes only each entry’s source controls; metadata endpoint hosts are never override fields',()=>{
 for(const family of Object.keys(schema))for(const row of D.definitions(family))assert.ok(!/manifest|metadata|tmdb|token|key/i.test(row.key));
 assert.deepEqual(D.fields('sources-fr','frembed-hosts').filter(f=>f.type==='text').map(f=>f.key),['frembedBaseUrl']);
 assert.deepEqual(D.fields('sources-en').filter(f=>f.type==='text').map(f=>f.key),['aniPmBaseUrl']);
 for(const family of Object.keys(schema))assert.equal(new Set(D.fields(family).filter(f=>f.key).map(f=>f.key)).size,D.fields(family).filter(f=>f.key).length);
});
function fr(settings){
 const calls=[],context=vm.createContext({module:{exports:{}},SCRAPER_SETTINGS:settings,console:{warn(){}},fetch:async(url,options)=>{calls.push({url,options});return {ok:true,status:200,url,text:async()=>JSON.stringify({tmdb:603,links:[{url:'https://cdn.example/video.mp4',lang:'vf'}]})};}});
 vm.runInContext(fs.readFileSync('providers/frembed-hosts.js','utf8'),context);return {calls,run:()=>context.module.exports.getStreams('603','movie'),fields:()=>context.module.exports.onSettings()};
}
test('installed native Frembed override changes API and Referer together; scoped reset restores maintained domain',async()=>{
 const saved={...credentials,frembedBaseUrl:'https://replacement.example'};
 for(const reset of [false,true]){
  const h=fr({...saved,sourceDomainsDefault:reset}),base=reset?'https://frembed.rest':'https://replacement.example';
  assert.equal((await h.run()).length,1);assert.equal(h.calls.length,1);assert.ok(h.calls[0].url.startsWith(base+'/api/films?'));assert.ok(h.calls[0].options.headers.Referer.startsWith(base+'/films?'));
  assert.ok(h.fields().some(f=>f.key==='frembedBaseUrl'));assert.equal(saved.xperienceManifestUrl,credentials.xperienceManifestUrl);
 }
});
