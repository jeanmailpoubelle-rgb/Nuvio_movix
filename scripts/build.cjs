const fs = require('node:fs');
const path = require('node:path');
const root = path.join(__dirname, '..');
const distributions = require('../config/distributions.json');
const readManifest = file => JSON.parse(fs.readFileSync(path.join(root, file)));
const manifest = readManifest(distributions.plus.fr);
const nativeManifest = readManifest(distributions.native.fr);
const nativeAnimeManifest = readManifest(distributions.native.anime);
if (manifest.scrapers.some(entry => entry.enabled && (entry.name !== 'Sources FR+' || typeof entry.sourceLabel !== 'string' || !entry.sourceLabel.trim()))) throw new Error('Active Sources FR entries require the shared name and a descriptive sourceLabel');
const endpoints = JSON.parse(fs.readFileSync(path.join(root, 'config/endpoints.json')));
const animeManifest = JSON.parse(fs.readFileSync(path.join(root, distributions.plus.anime)));
const animeConfig = JSON.parse(fs.readFileSync(path.join(root, 'config/anime-sama.json')));
for (const [native, mapped, name] of [[nativeManifest, manifest, 'Sources FR'], [nativeAnimeManifest, animeManifest, 'Anime-Sama']]) {
    if (native.name !== name || native.scrapers.some(s => s.version !== native.version || s.enabled && s.name !== name) ||
        JSON.stringify(native.scrapers.map(s => [s.id,s.filename,s.enabled,s.supportedTypes])) !== JSON.stringify(mapped.scrapers.map(s => [s.id,s.filename,s.enabled,s.supportedTypes])))
        throw new Error('Native/+ distribution identity or entry partition mismatch: '+name);
}

// Configuration is compiled locally; successful lookups never download config.
function https(value) {
    const url = new URL(value);
    if (url.protocol !== 'https:' || url.username || url.password || url.search || url.hash) throw new Error('Invalid endpoint: ' + value);
}
https(endpoints.catalogue.vidzy);
if (!Array.isArray(endpoints.catalogue.lulu) || !endpoints.catalogue.lulu.length) throw new Error('Expected Lulu player hosts');
endpoints.catalogue.lulu.forEach(value => {
    https(value);
    if (new URL(value).pathname !== '/') throw new Error('Expected a Lulu player origin');
});
if (!Array.isArray(endpoints.catalogue.mirrors) || !endpoints.catalogue.mirrors.length) throw new Error('Expected catalogue mirrors');
endpoints.catalogue.mirrors.forEach(https);
endpoints.catalogue.directories.forEach(entry => {
    https(entry.url);
    if (!/^[a-z]+$/.test(entry.brand) || !['labelled-table', 'open-button'].includes(entry.parser)) throw new Error('Invalid directory');
});
Object.values(endpoints.purstream).forEach(https);
https(endpoints.movix.directory);
if (endpoints.movix.mirrors.length > 2 || endpoints.movix.sites.length > 2) throw new Error('Too many Movix recovery endpoints');
endpoints.movix.sites.forEach(https);
endpoints.movix.mirrors.forEach(endpoint => { https(endpoint.api); https(endpoint.site); });
if (!endpoints.movix.catalogues.length || endpoints.movix.catalogues.length > 3 || endpoints.movix.catalogues.some(name => !['wiflix', 'fstream', 'coflix'].includes(name))) throw new Error('Invalid Movix catalogues');
if (!endpoints.movix.extra.length || endpoints.movix.extra.length > 3 || new Set(endpoints.movix.extra).size !== endpoints.movix.extra.length || endpoints.movix.extra.some(name => !['custom', 'omega', 'swiftflow'].includes(name))) throw new Error('Invalid extra catalogues');
if (!['auto', 'cinemeta', 'nuvio-catalog', 'disabled'].includes(endpoints.episodeMapping.inputCatalog)) throw new Error('Invalid episode input catalogue');
for (const value of [endpoints.episodeMapping.catalog, endpoints.episodeMapping.cinemeta]) {
    https(value);
    if (new URL(value).pathname !== '/') throw new Error('Expected an episode metadata origin');
}
https(endpoints.episodeMapping.tmdbApi);
if(endpoints.episodeMapping.tmdbApi.endsWith('/'))throw new Error('Expected TMDB API base without trailing slash');
const episodeBackends = ['custom', 'primary', 'direct', 'backup', 'vidzy', 'catalogue', 'frembed', 'premium', 'wiflix', 'fstream', 'coflix', 'omega', 'swiftflow', 'vodix'];
if (Object.keys(endpoints.episodeMapping.targets).length !== episodeBackends.length || episodeBackends.some(name => !['native', 'cinemeta', 'nuvio-catalog'].includes(endpoints.episodeMapping.targets[name]))) throw new Error('Invalid episode backend layout');
https(endpoints.frembed.base);
https(animeConfig.baseUrl);
if (typeof animeConfig.userAgent !== 'string' || !animeConfig.userAgent || animeConfig.userAgent.length > 512 || /[\r\n]/.test(animeConfig.userAgent)) throw new Error('Invalid Anime-Sama User-Agent');
Object.values(animeConfig.metadata).forEach(https);
const animeMapping=require('../config/anime-mapping.json');
[animeMapping.mappingBaseUrl,animeMapping.episodeApi].forEach(https);
if(!/^[a-f0-9]{16}$/.test(animeMapping.mappingRevision))throw new Error('Invalid Anime mapping pin');
if (animeConfig.minimumResolution !== 0 || animeConfig.targetSources !== 0) throw new Error('Anime-Sama must retain every resolution and no result target');
if (!['all', 'vf', 'vostfr'].includes(animeConfig.version)) throw new Error('Invalid Anime-Sama edition');
if (Object.keys(animeConfig.hostEntries).length !== animeManifest.scrapers.length ||
    animeConfig.hostEntries['anime-sama'] !== 'ansembed' ||
    new Set(animeManifest.scrapers.map(s=>s.id)).size !== animeManifest.scrapers.length ||
    Object.keys(animeConfig.hostEntries).some(id=>!/^anime-sama(?:-[a-z0-9-]+)?$/.test(id)) ||
    animeManifest.scrapers.some(s => !animeConfig.hostEntries[s.id] || s.filename !== 'providers/anime-sama.js' || s.name !== 'Anime-Sama+' || s.version !== animeManifest.version) ||
    new Set(Object.values(animeConfig.hostEntries)).size !== animeManifest.scrapers.length ||
    !Object.values(animeConfig.hostEntries).includes('other') ||
    Object.values(animeConfig.hostEntries).some(f => f !== 'other' && !endpoints.hosts[f])) throw new Error('Invalid Anime-Sama host entries');
if (!Number.isInteger(animeConfig.limits.requests) || animeConfig.limits.requests < 1 || animeConfig.limits.requests > 128 ||
    !Number.isInteger(animeConfig.limits.elapsedMs) || animeConfig.limits.elapsedMs < 1 || animeConfig.limits.elapsedMs > 45000 ||
    !Number.isInteger(animeConfig.limits.hostConcurrency) || animeConfig.limits.hostConcurrency < 1 || animeConfig.limits.hostConcurrency > 8 ||
    !Number.isInteger(animeConfig.limits.mobileHostConcurrency) || animeConfig.limits.mobileHostConcurrency < 1 || animeConfig.limits.mobileHostConcurrency > 8 ||
    !Number.isInteger(animeConfig.limits.mobileHostBudgetMs) || animeConfig.limits.mobileHostBudgetMs < 1 || animeConfig.limits.mobileHostBudgetMs > animeConfig.limits.elapsedMs) throw new Error('Invalid Anime-Sama limits');
if (!['', 'VF'].includes(endpoints.yablom.defaultLanguage)) throw new Error('Invalid Yablom default language');
if (!Array.isArray(endpoints.yablom.mirrors) || !endpoints.yablom.mirrors.length || endpoints.yablom.mirrors.length > 3) throw new Error('Invalid Yablom mirrors');
endpoints.yablom.mirrors.forEach(endpoint => {
    https(endpoint.site);
    if (new URL(endpoint.site).pathname !== '/') throw new Error('Expected a Yablom site origin');
    if (endpoint.search) { https(endpoint.search); if (new URL(endpoint.search).origin !== new URL(endpoint.site).origin) throw new Error('Yablom search/site mismatch'); }
});
if (!Array.isArray(endpoints.yablom.directories) || endpoints.yablom.directories.length > 2) throw new Error('Invalid Yablom directories');
endpoints.yablom.directories.forEach(endpoint => { https(endpoint.url); if (!['brand-address', 'fmhy'].includes(endpoint.parser)) throw new Error('Invalid Yablom directory parser'); });
if (!Number.isInteger(endpoints.streams.minimumResolution) || endpoints.streams.minimumResolution < 0 || endpoints.streams.minimumResolution > 16384) throw new Error('Invalid minimum resolution');
if (!Number.isInteger(endpoints.selection.targetSources) || endpoints.selection.targetSources < 1 || endpoints.selection.targetSources > 6) throw new Error('Invalid result target');
if (!Array.isArray(endpoints.selection.hostPriority) || new Set(endpoints.selection.hostPriority).size !== endpoints.selection.hostPriority.length || endpoints.selection.hostPriority.some(name => !endpoints.hosts[name] && name !== 'lulu')) throw new Error('Invalid host priority');
for (const [family, patterns] of Object.entries(endpoints.hosts)) {
    if (!/^[a-z]+$/.test(family) || !Array.isArray(patterns) || !patterns.length || patterns.some(pattern => !/^[a-z0-9.-]+(?:\.\*)?$/.test(pattern))) throw new Error('Invalid host family');
}
for (const key of ['requests', 'elapsedMs', 'hostConcurrency']) {
    const value = endpoints.limits[key];
    if (!Number.isInteger(value) || value < 1 || value > (key === 'elapsedMs' ? 45000 : key === 'requests' ? 32 : 16)) throw new Error('Invalid request limit');
}
if (!Array.isArray(endpoints.vodix.origins) || endpoints.vodix.origins.length !== 1 || endpoints.vodix.origins[0] !== 'https://vodix.top' || endpoints.vodix.maxBits !== 16 || endpoints.vodix.maxAttempts !== 524288 || endpoints.vodix.proofMs !== 8000) throw new Error('Invalid Vodix limits/origins');
const modules = {
    movix: ['episode-mapping.js', 'movix-domains.js', 'purstream-api.js', 'frembed.js', 'purstream-provider.js'],
    'movix-catalogues': ['episode-mapping.js', 'native-tmdb-input.js', 'movix-domains.js', 'movix-catalogues.js'],
    'movix-extra': ['episode-mapping.js', 'movix-domains.js', 'movix-extra.js'],
    vodix: ['episode-mapping.js', 'native-tmdb-input.js', 'movix-domains.js', 'vodix-proof.js', 'vodix.js'],
    nakios: ['episode-mapping.js', 'catalogue.js', 'vidzy.js'],
    'frembed-hosts': ['episode-mapping.js', 'frembed.js', 'frembed-provider.js'],
    yablom: ['yablom.js'],
    purstream: ['retired.js'],
};
let stale = false;
const moduleBundle = (file, name) => require('./bundling/module-bundle.cjs')(root, file, name);
function animeBundle() {
    return moduleBundle('src/anime-sama/native.js','AnimeSama') +
        'function getStreams(id,type,season,episode){return AnimeSama.getStreams(id,type,season,episode);}\n' +
        'function onSettings(){return AnimeSama.onSettings();}\n';
}
// Both products compile the same source. Native capability is enforced at runtime,
// not merely a settings default. Relative manifest filenames never change.
for (const profile of [
    {mapped:false, manifest:nativeManifest, anime:nativeAnimeManifest, frBase:'', animeBase:'plugins/anime-sama/'},
    {mapped:true, manifest, anime:animeManifest, frBase:'plugins/sources-fr-plus/', animeBase:'plugins/anime-sama-plus/'}
]) {
const entries = profile.manifest.scrapers.map(entry => ({...entry, target:profile.frBase+entry.filename})).concat(
    profile.anime.scrapers.map(entry => ({...entry, id:'anime-sama',target:profile.animeBase+entry.filename, anime:true})))
    .filter((entry,index,all)=>all.findIndex(other=>other.target===entry.target)===index);
for (const [displayOrder, entry] of entries.entries()) {
    const name = path.basename(entry.filename, '.js');
    const parts = name === 'purstream' ? modules[name] : ['common.js', 'extractors.js', 'resolvers.js', 'hls.js', 'selection.js', 'seek.js', 'mp4.js', 'media-validation.js'].concat(entry.anime ? [] : ['fr-presentation.js'].concat(modules[name]));
    const aes = name === 'purstream' ? '' : '/* aes-js 3.1.2\n' + fs.readFileSync(path.join(root, 'vendor/aes-js/LICENSE.txt'), 'utf8') + '\n*/\nvar NativeAES = (function () { var module = {exports:{}}, exports = module.exports;\n' + fs.readFileSync(path.join(root, 'vendor/aes-js/index.js'), 'utf8') + '\nreturn module.exports; })();\n';
    const output = `/* Generated by npm run build. Edit src/, not providers/.\n * SPDX-License-Identifier: GPL-3.0-only\n */\n(function () {\n'use strict';\nvar PROVIDER_NAME = ${JSON.stringify(entry.sourceLabel || entry.name)}, PROVIDER_ID = ${JSON.stringify(entry.id)}, VERSION = ${JSON.stringify(entry.version)};\n` +
        'var INPUT_METADATA_ENABLED = '+JSON.stringify(profile.mapped)+';\nvar PREVIEW_INPUT_REQUIRED = '+JSON.stringify(profile.mapped && (entry.anime || entry.id==='movix-tv' || entry.id==='french-vodix'))+';\nvar ENDPOINTS = ' + JSON.stringify(endpoints) + ';\n' +
        (entry.anime || name==='purstream' ? '' : moduleBundle('src/source-domains.js','SourceDomains')) +
        (entry.anime || !modules[name].includes('episode-mapping.js') ? '' : moduleBundle('src/input-metadata.js','InputMetadata')) +
        (entry.anime || name==='purstream' ? '' : moduleBundle('src/link-layout.js','LinkLayout')+'var DISPLAY_ENTRY_ORDER='+displayOrder+';var StreamOrder=(function(){var module={exports:{}};'+fs.readFileSync(path.join(root,'src/stream-order.js'),'utf8')+';return module.exports;})();\n') +
        aes + parts.map(file => fs.readFileSync(path.join(root, 'src', file), 'utf8')).join('\n') + (entry.anime ? '\n' + animeBundle() : '') +
        (!entry.anime && entry.hasSettings ? '\nfunction onSettings(){return '+(modules[name].includes('episode-mapping.js')?'InputMetadata.settingsFields().concat(':'')+'SourceDomains.fields("sources-fr",'+JSON.stringify(name)+',ENDPOINTS)'+(modules[name].includes('episode-mapping.js')?')':'')+';}\n' : '') +
        '\nif (typeof module !== "undefined" && module.exports) module.exports = { getStreams: getStreams' + (entry.anime || entry.hasSettings ? ', onSettings: onSettings' : '') + ' };\nelse if (typeof globalThis !== "undefined") {globalThis.getStreams = getStreams;' + (entry.anime || entry.hasSettings ? 'globalThis.onSettings=onSettings;' : '') + '}\nelse if (typeof global !== "undefined") global.getStreams = getStreams;\n})();\n';
    const target = path.join(root, entry.target);
    fs.mkdirSync(path.dirname(target),{recursive:true});
    if (process.argv.includes('--check')) {
        if (!fs.existsSync(target) || fs.readFileSync(target, 'utf8') !== output) { console.error(`Stale bundle: ${entry.filename}`); stale = true; }
    } else fs.writeFileSync(target, output);
}
}
// Separate settings-only report. Never add it to either playback manifest.
const diagnosticManifest=JSON.parse(fs.readFileSync(path.join(root,'plugins/episode-diagnostics/manifest.json')));
if(diagnosticManifest.scrapers.length!==1||diagnosticManifest.scrapers[0].supportedTypes.length!==0||!diagnosticManifest.scrapers[0].hasSettings)throw new Error('Diagnostic must not advertise media types');
const primary=fs.readFileSync(path.join(root,'plugins/sources-fr-plus/providers/movix.js'),'utf8');
const marker='\nif (typeof module !== "undefined" && module.exports)';
const extra='\n'+moduleBundle('src/anime-sama/native.js','AnimeSama')+'\n'+fs.readFileSync(path.join(root,'src/preview-diagnostics.js'),'utf8')+
    '\nfunction getStreams(id,type,season,episode){return previewDiagnosticStreams(id,type,season,episode);}' +
    '\nfunction onSettings(){return previewDiagnosticSettings();}\n';
if(primary.split(marker).length!==2)throw new Error('Diagnostic entrypoint marker mismatch');
const diagnostic=primary.replace('PROVIDER_ID = '+JSON.stringify(manifest.scrapers[0].id),'PROVIDER_ID = '+JSON.stringify(diagnosticManifest.scrapers[0].id)).replace('VERSION = '+JSON.stringify(manifest.version),'VERSION = '+JSON.stringify(diagnosticManifest.version)).replace(marker,extra+marker);
const diagnosticPath=path.join(root,'plugins/episode-diagnostics',diagnosticManifest.scrapers[0].filename);
if(process.argv.includes('--check')) {
    if(!fs.existsSync(diagnosticPath)||fs.readFileSync(diagnosticPath,'utf8')!==diagnostic){console.error('Stale diagnostic bundle');stale=true;}
} else {fs.mkdirSync(path.dirname(diagnosticPath),{recursive:true});fs.writeFileSync(diagnosticPath,diagnostic);}
// Sources EN is an independently versioned phone preview. Do not inject FR
// resolution/selection rules or change any existing provider's generated bytes.
const enManifest=JSON.parse(fs.readFileSync(path.join(root,'plugins/sources-en/manifest.json')));
const enConfig=JSON.parse(fs.readFileSync(path.join(root,'config/sources-en.json')));
if(enManifest.name!=='Sources EN+' ||enManifest.scrapers.length!==3||enManifest.scrapers.map(s=>s.id).join(',')!=='sources-en-anipm,sources-en-anipm-beta,sources-en-diagnostic'||enManifest.scrapers[2].supportedTypes.length!==0||enManifest.scrapers.slice(0,2).some(s=>s.name!=='Sources EN+'||s.supportedTypes.join(',')!=='movie,tv')||enManifest.scrapers.some(s=>s.version!==enManifest.version||s.filename!==enManifest.scrapers[0].filename||!s.hasSettings)||enConfig.minimumResolution!==0||enConfig.mappingBuckets!==64||!/^[a-f0-9]{16}$/.test(enConfig.mappingRevision))throw new Error('Invalid Sources EN preview configuration');
for(const field of ['betaServerPath','betaMediaPath'])if(!/^\/[A-Za-z0-9/-]+\/$/.test(enConfig[field]||''))throw new Error('Invalid Sources EN Beta endpoint path');
for(const field of ['baseUrl','embedOrigin','mappingBaseUrl','episodeApi','tmdbApi','referenceCatalog'])https(enConfig[field]);
const enEntry=enManifest.scrapers[0];
const enOutput='/* Generated by npm run build. Edit src/sources-en/. SPDX-License-Identifier: GPL-3.0-only */\n(function(){\n\'use strict\';\n'+
    moduleBundle('src/sources-en/native.js','SourcesEN')+
    'function getStreams(id,type,season,episode){return SourcesEN.getStreams(id,type,season,episode);}\nfunction onSettings(){return SourcesEN.onSettings();}\n'+
    'if(typeof module!=="undefined"&&module.exports)module.exports={getStreams:getStreams,onSettings:onSettings};else {globalThis.getStreams=getStreams;globalThis.onSettings=onSettings;}\n})();\n';
const enPath=path.join(root,'plugins/sources-en',enEntry.filename);
if(process.argv.includes('--check')){
    if(!fs.existsSync(enPath)||fs.readFileSync(enPath,'utf8')!==enOutput){console.error('Stale Sources EN bundle');stale=true;}
}else {fs.mkdirSync(path.dirname(enPath),{recursive:true});fs.writeFileSync(enPath,enOutput);}
// The APK and authenticated host updates use the exact same generated + bundles.
const hostCatalog = require('./host-engine-catalog.cjs')(root);
const hostPath = path.join(root,'hosted-engines/bundled.json');
if(process.argv.includes('--check')) {
    if(!fs.existsSync(hostPath)||fs.readFileSync(hostPath,'utf8')!==hostCatalog){console.error('Stale host engine catalogue');stale=true;}
}else {fs.mkdirSync(path.dirname(hostPath),{recursive:true});fs.writeFileSync(hostPath,hostCatalog);}
if (stale) process.exitCode = 1;
