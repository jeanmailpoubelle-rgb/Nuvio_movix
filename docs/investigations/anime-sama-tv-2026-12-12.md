# Anime-Sama `.tv` domain refresh — 12 December2026

The user reports the new `https://anime-sama.tv/` address and no links for
Apothecary Diaries S3E1 after changing ANSEmbed/Uqload settings. They confirm that
the default-domain switch is off. Do not attribute this to that switch.

Anime-Sama **1.2.24** / Anime-Sama+ **1.3.0-beta.31** use `.tv` as the maintained
site/API default. All six entry IDs, mapping rules, host budgets, signed media,
audio and independent settings remain intact. Explicit overrides are still
honoured. No additional discovery request, challenge solver or cookie transfer.

The override regression exercises `.tv` and a distinct custom origin, verifying
catalogue/inline-link API URLs and Referer together, and no old-origin requests.
Existing literal TV/Mobile override/reset tests preserve metadata slots and keys.
**536 Node tests /124 Python tests and both runtime suites pass.**

Live HTTP checks from this workspace receive **403 / cf-mitigated:challenge** on
both `.to` and `.tv`, including season3 VF/VOSTFR pages. A hostname change alone
cannot prove recovery from this challenge. This is separate from metadata:
focused run **49042803625** maps S3E1 to reference S1E49 consistently with both
saved metadata addons. That report has no confirmed source refs or media result;
its reporting job's success is not a playback pass. Do not claim a diagnosed
settings defect or restored phone playback from these results.

Signed **engine15**, source `c9afe52`, contains the new default for compatible
hosted addons, keeping API2/minApp10 and APK0.3.2. Signature and all nine remote
immutable file hashes verify. No APK reinstall is necessary.

Refresh the relevant plugin repository/profile to receive the new versions.
Blank source fields follow maintained defaults; explicit old-domain overrides
must be changed or ignored with the source-default switch. This does not erase
AIOmetadata/Xperience settings. The user's explicit `.tv` override is already the
intended address; Cloudflare/device-side access still needs separate evidence.

[Sanitized evidence](../../tests/evidence/anime-sama-tv-2026-12-12.json) retains
public status/header flags, reference mapping and workflow/release identifiers.
No private manifests, keys, signed URLs, cookies, response bodies or player logs
are published. This scoped check does not replace the 10 December deep audit.
