# Overall maintenance — 4 December 2026

The maintained source origins still respond directly: Anime-Sama `.to`, Frembed
`.rest`, Ani.pm `.pm` and Movix `.dog`. Ani.pm continues to announce `anipm.pk`;
its configured API origin is retained while the full EN controls work.

## Website and delivery review

The deployed Movix scan flagged eight changed modules: HLSPlayer, WatchMovie,
WatchTv, index, referralService, registry, vipDonationsService and vodixService.
Static review found player/subtitle lifecycle changes, Vodix progress/abort
callbacks, forced-caption propagation and image-decode compatibility handling.
The Vodix exchange helper is byte-identical to the preceding sample; movie/TV
API routes and the service/API-prefix inventory are unchanged. Referral/VIP
modules remain unrelated to our source discovery. The reviewed hash baseline
is updated and the repeated preflight passes. No downloaded website code was
executed and no Movix public-repository monitoring was added.

The hosted stable engine verifies against the pinned key, with all nine immutable
asset hashes matching: sequence 12, API 2, minimum app code 10, source `3632658`. The public
Host0.3.2 APK downloads successfully and matches its recorded release SHA256.
The initial delivery checks cover engine 12. The Yablom migration below requires
a FR plugin/hosted-engine refresh, with no new APK or runtime/API requirement.
Signed engine 13 contains the repaired bundles at source `3a56c0b`, retains API 2 /
minimum app code 10 and verifies against the same pinned key and all nine remote hashes.
Compatible hosts receive it through **Updates → Check for updates** or the
normal update schedule. Phone plugins refresh their repository in each profile.

## Repairs

Yadlov's root now explicitly announces `purdav.com`; the independent Yablom
directory confirms that origin. The new landing page publishes `/1ac2060`, whose
actual POST search form is `/1ac2060/home/purdav`. Matrix search returns the
expected movie and sequels. FR 1.8.34 / FR+ beta34 replace only the maintained
backup shortcut; the normal primary and bounded announcement/directory recovery
remain. The regression checks direct POST discovery without visiting the retired
domain or adding healthy-path requests. Metadata credentials/settings are unchanged.
The focused backup control drops from nine to five requests on each runtime;
observed cloud times drop from 6.03/7.79s to 3.20/4.19s (TV/Mobile). Those are
network samples, not physical-device performance guarantees. All18 native and
all 18 FR+ follow-up probes pass at source `3a56c0b`.

Jujutsu's VOE source makes 11 valid same-file redirects between mirrors. Python's
default ten-redirect bound fails before reaching the player; a bounded 20-redirect
follow-up returns four streams. This is separate from mapping or F7 decoding.
The audit now marks the observed exception as `transport: redirect-limit` and
`test-client-redirect-limit`, without exposing its text or signed URLs. Ordinary
302 responses retain their existing classification, and a successful sibling
does not hide the failed alternative. Redirect limits and production transport
are unchanged. Both literal runtime paths have a deterministic regression.

## Verification

After repair: 532 Node tests, 122 Python tests, both literal runtime suites and six
preflight tests pass. Sources EN passes all 19 private configured-input cases
with each of AIOmetadata and Xperience, including mapping, player contract,
video, preferred audio and captions. Vodix and Coflix each pass all 12 metadata
eligibility proofs; these are separate from media playback.

The actual scheduled mapping job on 3 December (run 47040924016) completed its
validation, regression gates, publication and legacy-URL refresh. It was about
21 hours old at the initial preflight, within the 36-hour freshness bound. An
unchanged mapping-data revision is not evidence that the daily updater failed.

## Full live scope and remaining findings

The deep workflow 47251610511 completed all 13 shards and 584 planned probes at
`0d4d2a7`: 134 pass, 306 attention, 144 not tested because the selected host is not
advertised. 320 probes return sources. These are strict audit outcomes, not 584
physical playback tests. The workflow retains its attention/initial website-hash
failures; its coverage merge succeeds. Repair follow-ups above exercise the final
source revision separately. The [sanitized evidence](../../tests/evidence/maintenance-2026-12-04.json)
records counts, hashes, delivery checks and limitations.

- Native controls cover 64 probes (25 pass, 25 attention, 14 unadvertised hosts).
- ANSEmbed returns sources in 52/52 probes. Smoothpre passes all 10 advertised
  controls; 42 do not advertise it. Uqload retains 24 pass, 22 attention, 6 unadvertised.
  Other returns sources in 32/52; some candidates still hit lookup/host budgets.
- Initial Vodix video checks pass 10/10; two preferred-audio alternatives fail.
  A fresh native 8/8 follow-up passes video, audio and captions. Do not erase the
  initial failures because of this recovery.
- Frembed's initial cloud requests sometimes fail at transport level. Its current
  public movie API responds 200 in three direct retries; Your Name then returns
  three readable streams on each runtime, with failed alternatives still visible.
  Ordinary premium recovery passes both fresh runtime probes after initial CDN 429.
- Several Movix samples recover compared with 30 November. Ippo's empty samples
  encounter explicit CDN 429 after their episode mapping is confirmed. Direct
  Purstream API 403, unsupported protocols and below 720p FR files remain distinct
  from mapping or parser regressions.
- Yablom's initial 16/18 snapshot contains the retired backup warning. Both final
  native and mapped 18/18 checks pass. No extra primary-path request is introduced.

Android core, release lint/assembly and the automated TV-navigation workflow
pass at the repaired source. This does not substitute for physical TV playback.

Literal runtime/HTTP checks do not establish physical Pixel/Xiaomi playback,
network switching, reboot or battery behaviour. Production still preserves
native/+ separation, explicit identity/date guards, FR's 720p minimum, complete
EN multi-audio masters, independent Standard/Beta entries and disabled SwiftFlow.
The Movix ID-hint prototype remains research-only; mapping and audio preferences
are unchanged.
