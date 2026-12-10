# Overall maintenance — 10 December 2026

Yablom's page redesign caused a confirmed Sources FR/native and FR+ regression:
search responses still echoed the query, but the old card parser found no movies.
All 18 initial Yablom checks returned no streams. The retired backup Purdav also
announced Zagziv. Other observed availability failures remain separate below.

## Yablom repair and delivery

Sources FR **1.8.35** / FR+ **1.9.0-beta.35** recognize the new `c__titre` cards,
adjacent `note` years, `titre-lettres` movie headings with adjacent `faits` years,
`grande-affiche` posters and primary `lecteur__film` iframes before the heading.
The legacy parser remains supported. Search paths must belong to the same
folder/brand/movie origin; year/poster evidence stays attached to its own movie.
Alternate names still require year/poster correspondence on search and detail
pages. Missing/wrong identities, foreign/nested paths and recommendation/ad
iframes cannot become streams.

Purdav's first-party announcement points to `zagziv.com`; its published entry
exposes POST `/65b2ee4/home/zagziv`. The configured backup uses this verified pair
without another announcement/landing traversal. Old user overrides and directory
recovery remain supported. No other settings, metadata slots or source ordering
are reset. Healthy discovery still takes five requests, preserving the original
signed master, audio and captions. No extra production media or quality probe.

Offline verification passes **535 Node tests / 124 Python tests**, both literal
runtime suites and all six maintenance-preflight tests. A separate modern-page
control runs the actual native and FR+ bundles on TV and Mobile: four of four
pass, each with one stream and five requests. These are wrapper checks, not
physical Xiaomi/Pixel playback.

## Initial full audit and repair verification

[Initial deep run 48666496846](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/48666496846)
completes all 13 shards and successfully merges **584 probes: 48 pass / 378
attention / 158 not tested**, with **178 returning sources**. The pre-repair
revision is `4218332`; the previous maintenance had 141 pass / 300 attention /
143 not tested and 326 returning sources. Movix API denial, Yablom's parser
failure and source/CDN availability explain this changed observation; it is not
an offline regression or a measurement of user-device performance.

An attention row can return working media while an advertised sibling fails.
A not-tested row means the selected host is not advertised, not a passing
resolver test. The strict live workflow remains red; the coverage summary itself
succeeds. The manually reviewed website preflight passes independently.

| Entry | Pass | Attention | Not tested |
| --- | ---: | ---: | ---: |
| vodix | 0 | 10 | 0 |
| frembed-hosts | 3 | 29 | 0 |
| movix | 2 | 66 | 0 |
| movix-catalogues | 0 | 32 | 30 |
| movix-extra | 0 | 44 | 0 |
| nakios | 0 | 38 | 0 |
| yablom | 0 | 18 | 0 |
| anime-sama | 14 | 38 | 0 |
| anime-sama-smoothpre | 2 | 8 | 42 |
| anime-sama-voe | 4 | 34 | 14 |
| anime-sama-uqload | 23 | 23 | 6 |
| anime-sama-vidmoly | 0 | 0 | 52 |
| anime-sama-other | 0 | 38 | 14 |

Fresh repair run **48669153742**, source `9b853b4`, passes **18/18 native and
18/18 FR+ Yablom probes**, including both mirrors and both directories on each
runtime. This followup is separate from the initial failed Yablom rows above.
Independent native smoke controls cover 64 probes (12 pass / 38 attention /
14 not tested); EN and input-proof inventories are also separate from the584.

## Ani.pm

Both configured adapters confirm all 19 episode mappings. All 14 Standard cases
pass discovery, master/video/caption checks with AIOmetadata and with Xperience.
The prior intermittent Standard origin change is not observed in these runs;
that does not establish a permanent fix of upstream redirects.

All five Beta cases report unavailable. Direct public checks of Hunter,
Apothecary and Jujutsu on **both** `ani.pm` and `anipm.pk` return HTTP200 with
`available:false, off:true` and the Beta origin `beta.cno.to`. Beta is explicitly
disabled upstream; changing metadata or the lookup domain does not restore it.
Do not guess a new media route, strip signed parameters, reuse an expired grant
or make the independent Standard entry wait for Beta. Keep the Beta entry for
possible upstream recovery; no EN mapping or player change is shipped.

## Movix and Vodix

The initial GitHub audit and an independent fresh native runner receive API403
from the maintained `.dog`/`.cash` and dynamically discovered `.ninja` API origins.
This blocks discovery before the Vodix host challenge. Local public checks of
these origins and `.paris` return the expected JSON. The local native Vodix run
passes six production movie/episode checks plus one helper; one helper cannot
verify preferred audio. Do not equate runner access denial with a retired domain
or globally broken video protocol. All 12 eligibility proofs pass independently
for each of Vodix and Coflix; proof alone is not playable media.

Local installed main-FR controls pass Matrix and Office on both runtimes. Dark
Knight returns no verified media in that sample; the failure remains visible.
The generic batch Cinemeta fallback still lacks the official TVDB episode ID
for Remarried Empress, and current source discovery is additionally affected by
runner API denial. Do not infer a new mapping rule from the failed inventory.

Static review of the deployed website finds:

- The advertised API origin changes from `.paris` to `.ninja`. Existing automatic
  discovery already finds it; working configured origins remain unchanged.
- `watch-heat` is playback heatmap/telemetry, not a stream source.
- Vodix's browser client adds bitmap/image subtitle UI; discovery and
  challenge/exchange contracts remain compatible. Native text sidecars remain
  supported; browser image-subtitle rendering is not claimed as native support.
- The Anime-Sama client changes only dependency names after normalization.
  Swiftflux still uses the disabled SwiftFlow MP4 route; Ibdov is discovery-only.
- The optional VIP donations module leaves the bounded entry dependency graph.

The reviewed baseline is refreshed after inspection. Downloaded website code is
never executed, no Movix public repository is monitored, and no new provider,
credential, forced audio preference or Movix→Anime-Sama mapping prototype is added.

## Mapping job and hosted engine

The actual scheduled mapping job on 10 December, run **48646050969**, successfully
completes validation, regression gates, publication and legacy URL refresh. It is
1.88 hours old at the initial preflight; scheduled jobs on 7–9 December also pass.
The published live mapping revision may differ from the compiled baseline by
design. No-op snapshots remain valid when the validated source rows are unchanged.

Before the repair, hosted engine13's signature and all nine immutable file hashes
verify against the pinned key (API2/minApp10). The public Host0.3.2 APK matches
SHA256 `47b91d2201e3009c78f8dc52cc8ca44a5251309aaec26d0c6d2ea9023a6e633f`.
Signed **engine14**, source `9b853b4`, delivers the repair with the same API2 /
minimum app code10. Its signature and all nine immutable remote hashes verify.
Compatible hosts can check engine updates without installing another APK.

Physical playback, cross-network cookies/tokens, ngrok, power/reboot and battery
behaviour remain outside these HTTP/runtime checks. FR's720p minimum, unknown
quality labels and strict per-family episode identity guards remain unchanged.

## Remaining source and device limits

ANSEmbed failures include HTTP403 from its media CDN. A focused native Smoothpre
Jujutsu S1E25 check returns a verified VF sibling on TV/Mobile, but its other
VidHigh edition produces no media; it remains an extraction coverage gap. VOE's
known Python redirect limit and Uqload network failures remain visible. No new
host alias or unverified player protocol is silently enabled.

The Android core/lint/assembly checks pass. The first TV navigation attempt has
one focus assertion failure out of ten; rerunning the failed job passes all ten
(run48669155348). The initial failure remains in Actions history. The app UI is
unchanged by this engine repair, and emulator success is not physical TV proof.

The [sanitized dated evidence](../../tests/evidence/maintenance-2026-12-10.json)
records source hashes, workflow IDs and separate retries. Expiring URLs, private
manifests, cookies, keys, raw player pages and logs are not committed.
