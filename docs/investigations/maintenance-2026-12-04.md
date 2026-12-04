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
asset hashes matching: sequence12, API2, minApp10, source3632658. The public
Host0.3.2 APK downloads successfully and matches its recorded release SHA256.
The initial delivery checks cover engine12. The Yablom migration below requires
a FR plugin/hosted-engine refresh, with no new APK or runtime/API requirement.

## Repairs

Yadlov's root now explicitly announces `purdav.com`; the independent Yablom
directory confirms that origin. The new landing page publishes `/1ac2060`, whose
actual POST search form is `/1ac2060/home/purdav`. Matrix search returns the
expected movie and sequels. FR1.8.34 / FR+ beta34 replace only the maintained
backup shortcut; the normal primary and bounded announcement/directory recovery
remain. The regression checks direct POST discovery without visiting the retired
domain or adding healthy-path requests. Metadata credentials/settings are unchanged.

Jujutsu's VOE source makes11 valid same-file redirects between mirrors. Python's
default ten-redirect bound fails before reaching the player; a bounded20-redirect
follow-up returns four streams. This is separate from mapping or F7 decoding.
The audit now marks the observed exception as `transport: redirect-limit` and
`test-client-redirect-limit`, without exposing its text or signed URLs. Ordinary
302 responses retain their existing classification, and a successful sibling
does not hide the failed alternative. Redirect limits and production transport
are unchanged. Both literal runtime paths have a deterministic regression.

## Verification

Offline before repair: 532 Node tests, 121 Python tests, both literal runtime suites and six
preflight tests pass. Sources EN passes all 19 private configured-input cases
with each of AIOmetadata and Xperience, including mapping, player contract,
video, preferred audio and captions. Vodix and Coflix each pass all 12 metadata
eligibility proofs; these are separate from media playback.

The actual scheduled mapping job on 3 December (run47040924016) completed its
validation, regression gates, publication and legacy-URL refresh. It was about
21 hours old at the initial preflight, within the 36-hour freshness bound. An
unchanged mapping-data revision is not evidence that the daily updater failed.

Literal runtime/HTTP checks do not establish physical Pixel/Xiaomi playback,
network switching, reboot or battery behaviour. Production still preserves
native/+ separation, explicit identity/date guards, FR's720p minimum, complete
EN multi-audio masters, independent Standard/Beta entries and disabled SwiftFlow.
The prior Movix ID-hint research and cancelled French-audio preference request
remain unimplemented; neither is an incidental maintenance change.
