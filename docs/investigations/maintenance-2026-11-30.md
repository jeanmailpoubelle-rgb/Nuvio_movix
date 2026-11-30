# Overall maintenance — 30 November 2026

The reviewed source origins remain reachable: Frembed `.rest`, Anime-Sama `.to`,
Ani.pm `.pm` and Movix `.dog`. Ani.pm's homepage still advertises `anipm.pk`;
that announcement alone does not require switching a working API origin.

The deployed Movix preflight detected changed HLSPlayer, WatchMovie, WatchTv,
index and registry chunks. Static review found HLS recreation-loop diagnostics
and changed build dependencies. The Vodix service is byte-identical to the
previous sample; the service/API-prefix inventory is unchanged. The registry is
identical after normalizing build identifiers and asset hashes. The reviewed
hash baseline is updated; the repeated preflight passes. No downloaded website
code was executed, and no Movix public-repository monitoring was added.

## Verification

Offline: 532 Node tests, 121 Python tests, both literal runtime suites and six
preflight tests pass. Sources EN passes all 19 private configured-input cases
with each of AIOmetadata and Xperience, including mapping, player contract,
video, preferred audio and captions. Vodix and Coflix each pass all 12 input
proofs; those checks establish metadata eligibility, not media playback.

The actual scheduled mapping job on 29 November (run46272428432) completed
validation, regression gates, data publication and legacy-URL refresh. It was
about 15 hours old at the preflight, within the 36-hour bound. The preceding two
scheduled executions also succeeded. The hosted stable engine's signature and
all nine immutable asset hashes verify: sequence12, API2, minApp10, source3632658.
The public Host0.3.2 APK also downloads successfully and matches the recorded
release SHA256. No new APK or engine release is needed for this baseline review.

The deep workflow46358263207 completed all 13 shards and 584 probes: 137 pass,
303 attention and 144 not tested because the selected host was not advertised.
336 probes return sources. These strict outcomes include failed alternatives;
they are not 584 physical playback tests. Separate native controls cover 64
probes (26 pass, 24 attention, 14 not tested). The workflow remains red for the
recorded attention rows and original website hash alert; its coverage merge
completed successfully. The reviewed local preflight passes.

The complete findings and follow-up probes are recorded in the
[dated sanitized evidence](../../tests/evidence/maintenance-2026-11-30.json).
Literal runtime and HTTP checks do
not establish physical Pixel/Xiaomi playback, network switching, reboot or
battery behaviour.

## Live findings

- Yablom passes 18/18 probes. Frembed's 32 strict attention rows and Nakios's
  2 pass/36 attention match the preceding sweep. Attention does not necessarily
  mean no streams: it also records failed alternatives or below-minimum files.
- Movix returns media in several controls that failed yesterday, including
  Chihiro, and ordinary Frembed premium recovery passes on both runtimes with
  fresh grants, readable playlists and media. Vidara and the Matrix catalogue
  controls also recover. Dood remains challenged; the final alias fix routes
  DoodStream to the known resolver rather than bypassing the host challenge.
- Vodix initially passes 7/10 probes. The remaining three encounter HTTP429 or
  HTTP errors verifying preferred audio/captions. A fresh separate cloud-native
  sweep passes Harry Potter and Game of Thrones on both runtimes, then encounters
  rate limits on later requests. A local retry receives HTTP403 instead. These
  are network-specific observations, not proof of a universal Vodix outage or a
  parser defect. Signed grants are never cached or modified to work around them.
- Movix's Dragons and some Haikyuu controls encounter explicit CDN HTTP429.
  The configured Haikyuu requests still confirm the expected TVDB episode
  mapping before the playlist request fails. A failed caption/audio alternative
  remains a failed check even if its video sibling passes.
- The generic Remarried Empress batch-release suite still lacks the official
  TVDB episode identity needed by its Cinemeta fallback. Primary proof and the
  separately checked Vodix/Coflix routes remain available. No guessed coordinate
  fallback or relaxed guard was introduced.
- Anime-Sama's ANSEmbed entry returns sources in 48/52 broad probes. Compared
  with yesterday, some VMPX playlists or segments now return HTTP403. A focused
  native retry restores one playable Haikyuu S3E1 edition on both runtimes;
  another edition remains denied. Jujutsu S3E1 retains two discovered streams,
  but only one passes its segment probe on each runtime. This is separate from
  mapping success, and a working sibling does not erase the denied edition.
- Uqload, VOE and Smoothpre retain their previous strict outcome counts. The
  Other entry gains one passing Apothecary Diaries Mobile probe. The FR shared
  Vidmoly Matrix control returns readable media on both runtimes, providing
  live extraction evidence absent from the preceding sweep. Anime-Sama's own
  Vidmoly entry still has no advertised candidate in its 52 selected samples;
  StreamWish has no observed extraction. These are separate coverage facts.

## Scope preserved

No new Kitsu adapter or FR AniBridge route was introduced. Native and configured
metadata tracks, identity/date guards, FR's 720p floor, original HLS audio/subtitle
groups, independent EN Standard/Beta entries and disabled production SwiftFlow
remain as before. No signed-media cache or extra normal-path request was added.
