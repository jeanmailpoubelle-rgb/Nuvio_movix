# Antigravity environment evaluation & maintenance check — 21 December 2026

> **Purpose:** Record the exact environment setup, offline test results, read-only maintenance findings, and environment limitations observed while evaluating **Antigravity** on `Nuvio_movix` (previously developed with Codex Cloud), so both tools can be compared objectively.
>
> **Scope:** Read-only evaluation. No production source code, configuration, generated bundle, version, or `main` history was modified. All reports generated locally remain in ignored `reports/`.

- **Base commit audited:** `3a2dd3f` (`Refresh validated Sources EN mapping data`, on `main`)
- **Date:** 2026-12-21 (UTC ~21:31–21:44)
- **Branch:** `docs/antigravity-evaluation-2026-12-21`
- **Sanitization:** Contains only public origins, HTTP statuses, test/probe counts, and sanitized diagnostics. No secrets, private manifests, raw HTTP/player bodies, cookies, signed URLs, or caption dialogue are included.

---

## 1. Environment Setup

### Preinstalled vs. Installed in VM

| Component | Status | Version / Details |
| --- | --- | --- |
| Node.js | Preinstalled | `v22.23.5` (no npm dependencies in [package.json](../../package.json)) |
| npm | Preinstalled | `12.2.2` |
| Python | Preinstalled | `3.12.16` (pyenv at `/opt/pyenv/shims/python3`) |
| `quickjs` (Python) | Installed via `pip` | `1.19.4` from [tests/requirements.txt](../../tests/requirements.txt) |
| JDK / `javac` | Preinstalled | OpenJDK `21.0.13.0.3` (`JAVA_HOME=/usr/lib/jvm/java-21-openjdk-amd64`) |
| Gradle | Fetched by `./gradlew` | `9.9.0` (note: Android build uses Kotlin `2.4.21` / AGP `9.5.1`) |
| Android SDK | Preinstalled | `ANDROID_HOME=/opt/android-sdk`, `platforms`: `android-34`, `android-35`, `android-36`; `build-tools`: `33.0.2`, `34.0.0`, `35.0.0`; `platform-tools` & `cmdline-tools` present |
| `gh` CLI | Preinstalled & connected | Authenticated to `github.com` for `jeanmailpoubelle-rgb/Nuvio_movix` |

### Environment Limitations Observed

1. **Android SDK 37 missing locally:** [android/addon-host/app/build.gradle.kts](../../android/addon-host/app/build.gradle.kts) specifies `compileSdk { version = release(37) }`, while `/opt/android-sdk/platforms` only has `34`–`36` preinstalled. `sdkmanager --list` shows `platforms;android-37.0` is available to download if `:app:lintRelease` / `:app:assembleRelease` is needed locally. It was **not** installed during this evaluation.
2. **No KVM / Android emulator:** `/dev/kvm` and `emulator` are absent, so [scripts/test_android_tv.sh](../../scripts/test_android_tv.sh) (D-pad TV instrumentation) cannot execute inside this VM.
3. **Optional CLI tools absent:** `ffprobe` (optional local codec initialization metadata checks) and standalone `qjs` binary are not installed.
4. **No private runtime secrets or signing keys:** None of `NUVIO_TMDB_API_KEY`, `NUVIO_XPERIENCE_MANIFEST_URL`, `NUVIO_AIOMETADATA_MANIFEST_URL`, `ANIME_HOST_*`, or `HOST_ENGINE_SIGNING_KEY` are set, and no APK release keystore is present.
5. **Cloudflare 403 on Movix API origins:** Direct requests from this VM to `api.movix.dog`, `api.movix.miami`, and `api.movix.cash` return HTTP `403` (`server=cloudflare`), matching the GitHub Actions runner behavior recorded in [maintenance-2026-12-20.md](maintenance-2026-12-20.md).
6. **No physical device verification:** Offline QuickJS fixtures and JUnit tests do not verify physical Android phone/TV playback, ExoPlayer/libmpv decoding, or remote network delivery.

---

## 2. Offline Verification Results

All existing offline test suites passed without modifying source code:

| Command | Result | Details |
| --- | --- | --- |
| `npm test` (`build.cjs --check` + `check-docs.cjs` + `node --test tests/*.test.cjs`) | **PASS** | `536/536` Node tests passed (`6.3s`); `94` Markdown files / `618` local destinations checked |
| `python3 scripts/quickjs_check.py --all --runtime both` | **PASS** | `10/10` runtime checks passed (all FR entries + Anime-Sama TV & movie, TV 1.0.0 & Mobile literal wrappers) |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | **PASS** | `124/124` Python tests passed (`14.6s`) |
| `./gradlew :core:test --console=plain` (in `android/addon-host/`) | **PASS** | `57/57` JUnit tests passed (`CachePolicyTest`: 7, `ConfigurationTest`: 4, `HostTest`: 15, `HostedEnginesTest`: 17, `IdentityTest`: 4, `RemoteTunnelTest`: 8, `SourceDomainsTest`: 2; build `2m20s` incl. Gradle 9.9.0 download) |

Minor compiler warning observed during `:core:test` (non-blocking):
- `HostedEnginesTest.kt:203` and `:255`: deprecated `ResponseBody.create(contentType: MediaType?, content: String)`.

Working tree check (`git status --short`) remained empty after all test runs.

---

## 3. Read-Only Maintenance Findings (2026-12-21)

### 3.1 Preflight & CI State

- **`python3 scripts/maintenance_preflight.py`:** **PASS**.
  - Deployed `https://movix.dog` matched the 20 December baseline: zero changed module fingerprints, services, or API prefixes across 12 scanned assets.
  - Scheduled `Sources EN daily mappings` run `50807940603` (`2026-12-21T13:10:28Z`, `8.46 h` prior) **succeeded** across all steps (stage/validate, regression gates, publish, legacy URL refresh).
- **Signed Engine 16 ([hosted-engines/stable.json](../../hosted-engines/stable.json)):** **PASS**.
  - RSA-SHA256 signature verified (`Verified OK`) against `hosted-engines/release-public.pem`.
  - `sequence: 16`, `api: 2`, `minApp: 10`, `revision: c98d36ce1af6`.
  - All `9/9` immutable file SHA-256 hashes match local `main`.
- **Recent GitHub Actions observations:**
  - `Upstream health audit` (`50590708040`, Dec 20): `failure` (expected for attention rows, documented in [maintenance-2026-12-20.md](maintenance-2026-12-20.md)).
  - `Anime-Sama Android host` (`49978174100`, Dec 17): `apk` job **succeeded** (`:core:test :app:lintRelease :app:assembleRelease`); `tv-navigation` **failed** resolving `org.jetbrains.kotlin.jvm:org.jetbrains.kotlin.jvm.gradle.plugin:2.4.21` (also logged `Unable to connect to adb daemon on port: 5037`). Because the `apk` job in the same run and this VM today resolved `2.4.21` cleanly, this looks transient.
  - `Publish verified host engines` (`49978492753`, Dec 17): `skipped`.

### 3.2 Sources EN+ Live Public Controls & Ani.pm Beta Recovery

Ran `python3 scripts/verify_sources_en.py --public-controls` (mapping revision `ad47b6255671b76f`, EN version `0.1.0-beta.23`):

- **Overall:** **16/19** pass after one transient retry (**14/14** Standard, **2/5** Beta).
- **Standard (14 cases):** All 14 return verified sources with `mapping_ok: true`. Initial sweep flagged `jjk-1-3` with one transient caption `URLError` on one of two streams (the other stream passed 28 caption checks, `media_failed: 0`, `audio_failed: 0`). A focused retry (`--case jjk-1-3`) **passed** with `2` sources and exit code `0`.
- **Direct public status of `/api/anime/beta-server/{anilistId}` on both `ani.pm` and `anipm.pk`:** Significant upstream recovery compared to [anipm-beta-2026-12-18.md](anipm-beta-2026-12-18.md) (`all off: true`) and [maintenance-2026-12-20.md](maintenance-2026-12-20.md) (Hunter empty):
  - `hunter` (`11061`): HTTP 200, `available: true`, **`148` episodes** on both domains.
  - `apothecary-s2` (`176301`): HTTP 200, `available: true`, **`24` episodes** on both domains.
  - `apothecary-s3` (`195516`): HTTP 200, `available: true`, **`11` episodes** on both domains.
  - `jjk-s1` (`113415`): still HTTP 200, `available: false`, `off: true` on both domains.
- **Beta verifier outcomes:**
  - `hunter-72-beta`: **PASS** (1 source, JA/EN audio, EN sidecar captions, HTTP 206 media sample).
  - `from-far-away-1-1-beta`: **PASS** (1 source, JA audio, EN/FR sidecar captions, HTTP 206 media sample).
  - `apothecary-2-1-beta`: **attention** (1 source, JA/EN audio, EN/FR sidecar captions, `media_failed: 0`, `captions_failed: 0`, `audio_failed: 0`, `expected_audio: false` — missing FR audio).
  - `your-name-beta`: **attention** (1 source, JA/EN audio, EN/FR sidecar captions, `media_failed: 0`, `captions_failed: 0`, `audio_failed: 0`, `expected_audio: false` — missing FR audio).
  - `jjk-1-1-beta`: **attention** (`0` sources; matches upstream `off: true`).

### 3.3 Configured Endpoint Checks (Read-Only HEAD / GET / Redirects)

Checked origins from [endpoints.json](../../config/endpoints.json), [anime-sama.json](../../config/anime-sama.json), and [sources-en.json](../../config/sources-en.json) with redirects disabled (no query strings or bodies logged):

- **HTTP 200:** `frembed.cv`, `movix.dog`, `movix.online/` (title references `movix.ninja`), `movix.miami`, `nakios.live`, `xatobam.com`, `zagziv.com`, `anime-sama.tv`, `ani.pm`.
- **301 Redirects worth verifying before changing config:**
  - `purstream.playbackSite` (`https://purstream.club`) → `301` `https://purstream.wiki/` (200, title `'Purstream - Wiki officiel'`).
  - `catalogue.mirrors[2]` (`https://movix.free`) → `301` `https://movix.rest/` (200, title `'Movix - Officiel Films et Séries en streaming 2026'`).
- **HTTP Errors:**
  - `catalogue.mirrors[1]` (`https://purestream.cc`) → `502`.
  - `api.purstream.id/api/v1` (and `/stream/603`) → `404` (`server=cloudflare`).
  - `api.movix.dog`, `api.movix.miami`, `api.movix.cash` (and `movix.cash`) → `403` (`server=cloudflare`).

### 3.4 Sources FR+ / Anime-Sama+ Smoke Live Audit

Ran `python3 scripts/audit.py --track plus --profile smoke --skip-offline --runtime both --max-seconds 300`:

| Provider / Entry | Result | Key Observations |
| --- | --- | --- |
| `vodix` (`vodix-empty-avengers`) | `attention` (0 sources) | `api.movix.dog`, `api.movix.cash`, `api.movix.ninja` all HTTP `403` |
| `frembed-hosts` (`matrix`) | `attention` (0 sources) | `frembed.cv` returned `404` / status `0`; mobile resolved 1 Uqload link (`480p`, filtered below 720p) |
| `frembed-hosts` (`office`) | `attention` (1 playable, `media=1/1`) | VOE (`allisonargueworker.com`) playable (HTTP 200); Dood (`playmogo.com`) returned 0 sources; 1 `frembed.cv` status `0` |
| `movix` (`matrix`, `office`) | `attention` (1 playable, `media=1/1`) | All 3 Movix API hosts returned `403` (1 status `0` on `api.movix.ninja`), yet fallback still yielded 1 verified source on TV & Mobile |
| `movix` (`jjk-20`) | `attention` (0 sources) | All 3 Movix API hosts returned `403` |
| `movix-catalogues` (`matrix`, `office`) | `attention` (0 sources) | All 3 Movix API hosts returned `403` |
| `movix-extra` (`matrix`, `office`, `jjk-custom-seasonal`) | `attention` (0 sources) | All 3 Movix API hosts returned `403` (`jjk-custom-seasonal` also flagged `episode-mapping-differs`) |
| `nakios` (`matrix`, `office`) | `attention` (0 sources) | `vidzy.org` returned HTTP `404` |
| `yablom` (`matrix`) | `blocked` | `metadata-key-missing` (`NUVIO_TMDB_API_KEY` not configured in VM) |
| `anime-sama` (ANSEmbed) | **5/6 pass**, 1 `attention` | `media=2/2` on JJK Mobile, JJK seasonal TV/Mobile, Bleach TV/Mobile; JJK TV `media=1/1` with 1 `ansembed.net` status `0` |
| `anime-sama-smoothpre` | 4 `attention`, 2 `not-tested` | JJK & JJK seasonal returned `media=1/1` via `smoothpre.com` (`vidhigh-stream.com` returned 0); Bleach `host-not-advertised` |
| `anime-sama-voe`, `-uqload`, `-vidmoly`, `-other` | `not-tested` (24 probes) | `voe/jjk/tv` hit `probe-timeout`; remaining 23 hit the 300 s `--max-seconds` smoke budget (`audit-budget-exhausted`) |

---

## 4. Untested / Coverage Gaps

- **Private configured-input checks:** `verify_input_metadata.py`, `verify_vodix_input.py`, `verify_fr_batch_input.py`, `verify_xperience_*.py`, and configured `verify_sources_en.py` were **not** run (no private manifest or TMDB secrets in this VM).
- **Deep matrix & native smoke track:** Only the `plus` smoke profile was run locally (capped at 300 s), not the full 584-probe deep matrix or `--track native` smoke sweep.
- **Remaining Anime-Sama entries:** `voe`, `uqload`, `vidmoly`, and `other` did not complete within the 300 s smoke budget.
- **Android app build/lint & TV UI:** `:app:lintRelease` and `:app:assembleRelease` were skipped because `platforms;android-37.0` is not preinstalled; TV emulator tests require KVM.
- **Media/codec & physical playback:** No `ffprobe`, no physical phone/TV testing.

---

## 5. Questions for Codex Cloud Review

1. **Tooling & environment parity:** Based on the setup and results above, are there any subtle gaps in how Antigravity ran the offline/maintenance suites compared to how Codex Cloud runs them (e.g., `android-37.0`, `ffprobe`, secret injection for private workflows, or default audit budgets)?
2. **Domain / redirect follow-ups:** Should `purstream.club` → `purstream.wiki` and `movix.free` → `movix.rest` be investigated further for [endpoints.json](../../config/endpoints.json), and is `purestream.cc` returning `502` a known temporary outage or a retirement candidate?
3. **Ani.pm Beta recovery:** Since `hunter` (148 eps), `apothecary-s2` (24 eps), and `apothecary-s3` (11 eps) now report `available: true` on both `ani.pm` and `anipm.pk` (with `hunter-72-beta` passing and `apothecary-2-1-beta` / `your-name-beta` playable without FR audio), should the dated status note in [anipm-beta-2026-12-18.md](anipm-beta-2026-12-18.md) / [handoff.md](../handoff.md) be updated (or kept as-is until the next full maintenance)?
4. **CI & Android hygiene:** Is the Dec 17 `tv-navigation` failure (`org.jetbrains.kotlin.jvm:2.4.21` resolution error in run `49978174100`) worth rerunning, and are the two `ResponseBody.create` deprecation warnings in `HostedEnginesTest.kt` worth cleaning up on the next Android change?
5. **Working across both agents:** What guardrails or workflow recommendations do you have if both Codex Cloud and Antigravity are used on `Nuvio_movix` (e.g., branch/PR hygiene, `AGENTS.md` updates, avoiding conflicting docs/evidence updates, or handling secrets)?
