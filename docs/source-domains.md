# Source-domain overrides and safe reset

Source addresses are optional advanced settings. Maintained defaults remain the
normal setup and add no discovery requests. They do not change episode ordering,
metadata providers, audio policy, resolver protocols or signed playback URLs.

## Phone plugins

Refresh each repository in each Nuvio profile. Open the relevant entry's gear.
Leave a source field blank to follow maintained defaults. To use a published new
address, enter its HTTPS origin and leave **Utiliser uniquement les domaines par
défaut** off. A Purstream direct API field includes its `/api/v1` path; website
fields accept only origins, without credentials, paths, queries or fragments.

Turn **Utiliser uniquement les domaines par défaut** on to restore maintained
addresses for this entry. This switch **ignores, but does not erase, saved domain
overrides**. Turn it off to use them again. It never modifies AIOmetadata or
Xperience manifests, the active metadata adapter, episode order, API keys,
custom mappings, editions or any other setting. Avoid Nuvio's general reset-all
command if you want to preserve those settings.

| Entry | Optional controls |
| --- | --- |
| FR native/+ Frembed | Frembed site/API |
| FR native/+ Purstream API/Cpasmal | Movix API/site, Purstream direct API/site and Frembed recovery |
| FR native/+ Vodix, Movix/Catalogues, Movix/Extra | Movix API and site/Referer |
| FR native/+ Nakios | Preferred catalogue site; maintained recovery remains bounded |
| FR native/+ Yablom | Preferred site; search form is discovered, not guessed |
| Anime-Sama native/+ | Anime-Sama site/API |
| EN+ Standard, Beta and diagnostic | Ani.pm site/API |

Settings are per installed entry/profile. These are source-website overrides,
not editable host-family patterns. The Ani.pm override does not rewrite Settlar,
Beta media, mapping-service or metadata origins. Standard and Beta remain
independent. A bad override fails closed; no private manifest is sent to it.
Movix API and website fields are independent: change both only when both moved.
Either explicit Movix override pins that endpoint pair and disables automatic
mirror switching for that lookup. Custom website origins never enter the shared
healthy-default cache, so resetting cannot revive a previous custom Referer.

## Sources Host

Host0.3.2 adds the same controls to each addon's editor. Select maintained
addresses or custom overrides, then **Save addon**. **Reset source domains only**
clears only the domain fields in that form and selects maintained defaults; save
to apply, or Cancel to discard. The reset removes legacy catalogue/Yablom mirror
overrides too, without changing shared Metadata credentials, TMDB key, SSH key,
ngrok connection, addon identity/token/access, other addons or other options.

The UI uses `config/source-domains.json`, shared with the plugins. The engines
perform the actual lookup with an isolated effective configuration. The reset
switch is supported by updated engines on older compatible hosts too; the new
editor controls themselves require APK0.3.2. Install over the existing app with
the original certificate. Engine updates do not install Android UI changes.

## Maintenance

Frembed moved `.pics` → `.rest` on29 November2026. A current-origin movie and
series API request succeeds; the old origin redirects and rejects the stale
Referer with403. Change the API base and matching Referer/Origin together. No
redirect preflight is added to normal requests. Explicit old overrides must be
updated, cleared or ignored with the scoped default switch.

Domain movement does not prove protocol compatibility: test the actual API and
ordinary grant/media flow before changing maintained defaults. Invalid HTTPS
origins stop before requests. Never auto-trust an unrelated mirror/search result,
strip media capability parameters or execute downloaded site JavaScript.
