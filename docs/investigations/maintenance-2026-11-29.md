# Source domains and overall maintenance —29 November2026

Frembed moved `.pics` → `.rest`. The old origin redirects, but its stale Referer
is rejected with403. Direct current-origin movie and series APIs respond200;
ordinary premium recovery also passes with a fresh grant, readable HLS and a
video segment on both literal runtimes. Update the base/Referer/Origin together,
without a normal-path redirect probe.

The release adds [optional source-domain controls and safe reset](../source-domains.md)
to FR native/+, Anime-Sama native/+ and EN+. Both metadata manifests, API keys,
metadata choice/order, custom mappings and all other settings remain intact.
Host0.3.2 adds the editor UI; compatible Host0.3.1 receives default-domain fixes
through signed engine12 without an APK update. Native gears do not acquire a
private-metadata requirement. User overrides stay explicit and per entry/addon.

A website-only Movix override could previously populate the healthy-default cache.
Custom endpoint pairs now stay isolated; either explicit override disables mirror
switching for that lookup. Reset returns to maintained origins without reviving a
previous custom Referer. The identified DoodStream alias redirects to the known
playmogo.com player and now uses the existing resolver. Its cloud challenge remains
unavailable; no new resolver protocol, media probe or resolution guess was added.

## Verification and live scope

532 Node,121 Python and57 host-core tests pass. Both literal runtime suites pass,
as do release lint/assembly and10 actual Android TV D-pad emulator tests. The reset
test checks both manifests, TMDB key, token/access, other options and encrypted SSH
identity. The signed APK retains the original certificate/package and all four
ABIs; all nine engine asset hashes and the shared schema were checked inside it.

The deep workflow completed all13 shards and584 installed-entry/owned recovery
probes:143 pass,297 attention,144 not tested because the host is not advertised.
These are strict audit outcomes, not584 playback attempts. Some attention rows
return readable media after failed search candidates or an unavailable alternative.
The [sanitized aggregate](../../tests/evidence/maintenance-2026-11-29.json) records
per-entry counts, sources and limitations. The deep sweep used e0007c6; final cache/
alias repairs at3632658 have targeted follow-ups and the complete offline suites.

Separate controls:64 native probes; EN19/19 with each of AIOmetadata and Xperience
(including masters/video/preferred audio/captions); Vodix and Coflix12/12 metadata
proofs each. Vodix's ten discovery/media controls and Yablom's18 probes pass.
An Office HTTP429 clears on a fresh two-runtime retry. Generic batch-release
Remarried Empress still lacks the official TVDB episode ID required by Cinemeta;
primary proof and Vodix/Coflix remain available. Do not guess a mapping to turn
that audit green.

The daily mapping job actually ran on28 November (run46154027611), passed its
validation/regressions/publication/legacy-refresh steps and was fresh under the
36-hour bound. The deployed-website preflight flagged changed modules. Manual
static review confirmed the owned Vodix API/challenge/exchange schema remained
compatible. The current website code includes caption labels/order and seek
storyboard support; a changed module hash alone does not prove a protocol change.
No new service/API prefixes were found. The reviewed preflight passes. No Movix
public-repository monitoring or downloaded-code execution was added.

## Remaining findings

- Some external hosts return404/403/5xx, time out or rate-limit requests. Other
  returned files are below the existing FR720p minimum. Keep these visible.
- The main ANSEmbed entry returned sources in52/52 probes; some carry failed-search
  warnings. Selected VOE/Other links can still be unavailable despite other hosts
  working. The screenshot label “Vidmoly” does not prove the actual host family.
- Vidmoly and StreamWish have no live extraction proof in this matrix. A missing
  host in a selected title is a coverage gap, not an extraction success.
- Byse, Stream Origin and Superplayer need distinct protocol work. They were
  inspected as public frontend data and were not falsely classified as VOE/Dood.
- The isolated legacy SwiftFlow audit can still advertise BlinkFlux; installed
  production keeps SwiftFlow disabled and does not query it.
- Sendvid's historical TV1.0.0 text-only bridge limitation and CDN challenges remain.
  Literal-runtime checks do not establish physical Pixel/Xiaomi playback, ngrok,
  reboot or battery behaviour.
