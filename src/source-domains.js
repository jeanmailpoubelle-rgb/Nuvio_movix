// User-selected public source addresses only. Never read/write metadata credentials.
const schema=require('../config/source-domains.json');
const resetKey='sourceDomainsDefault';
const legacy={'sources-fr':['catalogueMirrors','yablomMirrors']};
function definitions(family,entry) {
  return (schema[family]||[]).filter(row=>!entry||!row.entries||row.entries.includes(entry));
}
function normalize(value,allowPath=false) {
  if(typeof value!=='string')throw new Error('SOURCE_DOMAIN_INVALID');
  const input=value.trim().replace(/\/+$/,'');
  const match=/^https:\/\/([a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)+)(\/[^\s?#@\\]*)?$/i.exec(input);
  if(!match||/^[\d.]+$/.test(match[1])||!/[a-z]/i.test(match[1])||(!allowPath&&match[2])||
    match[2]&&(!/^\/[a-z0-9._~/-]+$/i.test(match[2])||match[2].split('/').some(p=>p==='.'||p==='..')))throw new Error('SOURCE_DOMAIN_INVALID');
  return 'https://'+match[1].toLowerCase()+(match[2]||'');
}
function effective(settings={},family) {
  const rows=definitions(family),keys=rows.map(row=>row.key).concat(legacy[family]||[]);
  if(settings[resetKey]===true) {
    const copy={...settings};for(const key of keys)delete copy[key];
    // Nakios historically accepted siteBase as a catalogue override too.
    if(family==='sources-fr')delete copy.siteBase;
    return copy;
  }
  const active=rows.filter(row=>settings[row.key]!=null&&settings[row.key]!=='');
  if(!active.length)return settings;
  const copy={...settings};for(const row of active)copy[row.key]=typeof settings[row.key]==='string'&&!settings[row.key].trim()?'':normalize(settings[row.key],!!row.path);
  return copy;
}
function fields(family,entry,defaults={}) {
  const rows=definitions(family,entry);
  return [
    {type:'info',label:'Domaines des sources — facultatif. Vide = adresse maintenue par le plugin. Ne modifie ni les manifestes AIOmetadata/Xperience ni la clé TMDB.'},
    {type:'toggle',key:resetKey,label:'Utiliser uniquement les domaines par défaut',defaultValue:false,description:'Ignore les adresses personnalisées sans les effacer. Aucun autre réglage ne change. Désactiver pour utiliser les champs ci-dessous.'},
    ...rows.map(row=>({type:'text',key:row.key,label:row.label,placeholder:row.defaultPath.split('.').reduce((o,k)=>o?.[k],defaults)||'https://…',description:row.path?'URL HTTPS complète de l’API, chemin conservé. Vide = défaut.':'Origine HTTPS uniquement, sans chemin, paramètre ni identifiant. Vide = défaut.'}))
  ];
}
module.exports={definitions,normalize,effective,fields,resetKey};
