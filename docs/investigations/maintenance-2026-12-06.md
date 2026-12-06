# Overall maintenance — 6 December 2026

The maintained origins still respond directly: Anime-Sama `.to`, Frembed `.rest`,
Ani.pm `.pm`, Movix `.dog`, and both Yablom mirrors (`xatobam.com`, `purdav.com`).
The Purdav shortcut published in the previous maintenance remains configured.

## Deployed website review

The website preflight detected a new `swiftfluxService`, the `ibdov` API prefix
and changed deployed modules. Static inspection shows that Swiftflux is a client
for the already known `/api/swiftflow/mp4/resolve` route. Production SwiftFlow
remains disabled; detecting a website module does not authorize or enable it.

The new `/api/ibdov/movie/{id}` route returns movie/player inventory. It is not an
installed Sources FR integration or verified media resolver. Record it for future
coverage decisions; do not silently add requests, duplicate players or a new
unsupported protocol to the plugins. Public Matrix inventory responds on both
`api.movix.dog` and the website's `api.movix.paris` origin. Existing Vodix movie
inventory also responds on both, so its maintained API origin is retained.

Vodix moves embedded-caption registration into a shared frontend module; its
owned discovery/challenge/exchange schema remains compatible. Anime-Sama's site
client retains its TMDB/episode APIs and adds catalogue/home presentation fields.
The earlier ID-hint prototype remains unshipped in our plugin. Reviewed inventory
and module hashes are refreshed without executing downloaded website code or
monitoring the Movix public repository.

## Verification

Offline: 532 Node tests, 124 Python tests and both literal runtime suites pass.
The actual scheduled mapping job on 6 December (run 47661197709) completes its
validation, regression gates, publication and legacy-URL refresh. It was about
1.7 hours old at the initial preflight, within the 36-hour freshness bound.

The hosted engine 13 signature and all nine immutable file hashes verify against
the pinned key (API 2/minimum app code 10, source `3a56c0b`). The public Host 0.3.2 APK matches its
recorded release SHA256. A maintenance baseline/documentation review alone needs
no plugin, engine or APK version bump.

## Complete live audit

[Deep run 47671298846](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/47671298846)
finishes all 13 shards and successfully merges full coverage: **584 probes,
141 pass / 300 attention / 143 not tested**, with **326 returning sources**.
The previous deep run had 134 pass / 306 attention / 144 not tested and 320
returning sources. These are separate observations, not a measured improvement
caused by this tooling-only change.

An attention row can return playable media while another advertised candidate,
audio track or caption fails. A not-tested row means the selected host was not
advertised; it does not establish a working resolver. The workflow correctly
remains red because it preserves these failures, the initial EN origin issue
and the website baseline alert present when it started. The reviewed website
preflight passes separately.

| Entry | Pass | Attention | Not tested |
| --- | ---: | ---: | ---: |
| vodix | 8 | 2 | 0 |
| frembed-hosts | 0 | 32 | 0 |
| movix | 38 | 30 | 0 |
| movix-catalogues | 6 | 40 | 16 |
| movix-extra | 0 | 44 | 0 |
| nakios | 4 | 34 | 0 |
| yablom | 18 | 0 | 0 |
| anime-sama | 23 | 29 | 0 |
| anime-sama-smoothpre | 10 | 1 | 41 |
| anime-sama-voe | 4 | 34 | 14 |
| anime-sama-uqload | 24 | 22 | 6 |
| anime-sama-vidmoly | 0 | 0 | 52 |
| anime-sama-other | 6 | 32 | 14 |

Independent native controls cover another 64 probes (26 pass / 24 attention /
14 not tested). EN and private-input proofs below are separate inventories,
not part of the 584-probe total.

## Source EN origin observation

The initial Xperience run confirms episode mappings in all 19 cases, but all 14
Standard cases stop at `EN_ORIGIN_CHANGED`; all five Beta cases pass. The full
AIOmetadata run passes 19/19. Fresh local native controls for Hunter and Apothecary
also pass, and a public session trace stays on the configured website/embed/media
origins. Fresh focused private checks pass with each metadata adapter.

This does not establish a permanent domain migration or a metadata-provider
mapping regression. Keep the original failed run visible, and do not relax an
origin check or automatically trust a destination that was not verified. The full
fresh Xperience rerun passes 19/19 as well. Fresh public controls with the new
telemetry pass Hunter Standard and Beta and report no origin change. Rerun
evidence and the broad source audit are recorded separately.

A later automatic check after publication (run 47674184130, AIOmetadata)
reproduces the same 14 Standard failures / five Beta passes. The new telemetry
now identifies 26 HTTP200 final-origin changes from `media.settlar.io` to
`embed.settlar.io`. Thus the intermittent failure is **not specific to Xperience**.
The origin guard rejects the response before interpreting it; HTTP200 and an
owned destination alone do not prove a valid same-episode master. A fresh
focused run 47674454014 passes again. Three additional independent focused
runners (47674511403, 47674513977, 47674516531) also pass. No failing redirected
body was captured in these successful checks; its HLS validity remains unknown.
Do not describe the successful rerun as a
permanent resolution of this upstream behaviour.

Maintenance reports now retain `http_origin_changes`: public source/destination
hosts and port facts, path/query equality booleans and an HLS-prefix boolean.
Configured metadata hosts are redacted; actual paths, query
strings, tokens, headers and bodies are excluded. Both literal bridges have
regressions showing that the extra reporting adds no requests and still rejects
an untrusted origin. This changes tooling only, not the plugin trust policy.

Physical Pixel/Xiaomi playback, network switching and idle/battery/reboot behaviour
are outside literal-wrapper/HTTP verification. Existing metadata/date/identity
guards, FR's 720p floor, complete multi-audio masters, settings and disabled source
routes remain unchanged.

## Remaining availability limits

Yablom passes all 18 installed-entry checks, retaining the previous maintenance's
Purdav repair. Vodix passes eight of ten initial checks; a fresh native retry
passes seven of eight. HP7's Mobile helper remains unavailable, and the original
TV preferred-audio failure remains recorded. Metadata-input eligibility passes
12/12 for each of Vodix and Coflix; these proofs do not establish media playback.
The generic batch check still cannot borrow an absent official TVDB episode ID
for Remarried Empress's Cinemeta backup. Primary proof is independent.

Anime-Sama's few additional ANSEmbed failures include an upstream503 and website
network errors. VOE's known Python redirect-count limit remains a test-transport
limitation, not a reason to change mapping or return unchecked sources. Source
menus, resolver extraction and final media availability remain separate checks.

See the [sanitized dated evidence](../../tests/evidence/maintenance-2026-12-06.json)
for workflow IDs, aggregate counts and distinct rerun results. Raw local reports
and expiring media URLs are not committed. All product versions stay unchanged;
Sources Host continues to use signed engine13 without a new APK.
