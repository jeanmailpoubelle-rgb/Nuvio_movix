# Overall maintenance — 21 December 2026

Read-only maintenance pass against `main` commit `3a2dd3f50e5e8878b7a365d26c534909e6fbb40f`
(branch `maintenance/2026-12-21`). No production code, configuration, generated
bundle, plugin version, or signed engine package was modified; `docs/antigravity-evaluation-2026-12-21`
remains separate and unmerged as reference.

- **Latest scheduled daily mapping job:**
  [Sources EN daily mappings (`50807940603`)](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/50807940603)
  (2026-12-21 13:10 UTC, ~8.8 h before audit) **passed** all steps: stage and
  validate immutable data, regression gates, publish (resulting commit `3a2dd3f`),
  and legacy URL refresh.
- **Full live audit:**
  [Upstream health audit (`50908670887`, `profile=deep`, `runtime=both`)](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/50908670887)
  completed all 13 entry shards plus `plan`, `preflight`, `native-controls`,
  `sources-en` (both saved metadata adapters), `vodix-input`, and `summary`.
  Merged FR+/Anime-Sama+ matrix: **584 probes — 76 pass, 355 attention, 153 not
  tested**, with sources returned in **206** probes.
- **Android TV CI rerun:**
  [Anime-Sama Android host (`49978174100`)](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/49978174100)
  reran the failed `tv-navigation` job once (job `157147398581`). The Dec 17
  Kotlin `2.4.21` resolution error did not reproduce; **9/10 tests passed**,
  with one null-view failure in `focused()` at `TvNavigationTest.kt:41` (timing
  is a likely cause; the logs do not establish that it is emulator-specific).

## Workflow & job summary

| Workflow / Job | Status | Notes |
| --- | --- | --- |
| `Sources EN daily mappings` (`50807940603`) | **pass** | Validation, gates, publish (`3a2dd3f`), legacy URL refresh all succeeded |
| `health.yml` / `plan` | **pass** | Offline Node/Python/QuickJS checks and 13-shard matrix plan |
| `health.yml` / `preflight` | **pass** | Deployed `https://movix.dog` unchanged vs. Dec 20 baseline (12 assets); daily job verified |
| `health.yml` / `sources-en (aiometadata)` | **attention** (job exit 1) | **16/19 pass** (14/14 Standard, 2/5 Beta; compiled baseline `ad47b6255671b76f`, used revision `ff15f33f77033759` on all 19 cases); `apothecary-2-1-beta` & `your-name-beta` playable without FR audio; `jjk-1-1-beta` 0 sources (`off: true`) |
| `health.yml` / `sources-en (xperience)` | **attention** (job exit 1) | **16/19 pass** — identical outcomes and used revision (`ff15f33f77033759`) to AIOmetadata; zero media/caption/audio failures on returned streams |
| `health.yml` / `vodix-input` | **partial** (job exit 1) | Vodix **12/12 pass**, Coflix **12/12 pass**; batch-release **12/12** `nuvio-catalog` mappings pass (`0/12` Cinemeta: missing TVDB episode ID; live discovery 0 sources on runner 403s) |
| `health.yml` / `native-controls / native` | **attention** (job exit 1) | **14 pass, 36 attention, 14 not-tested** (64 probes, **24** with sources) |
| `health.yml` / `audit (yablom, french-yablom)` | **pass** | **18/18** live probes passed |
| `health.yml` / remaining 12 `audit` shards | **attention** (job exit 1) | Details below; `summary` merged all 13 shards cleanly (**pass**) |
| `anime-host-android.yml` (`49978174100`) / `apk` | **pass** | Built, linted, and tested cleanly on Dec 17 (`Configured hosted Hunter IMDb control` skipped) |
| `anime-host-android.yml` (`49978174100`) / `tv-navigation` rerun (`157147398581`) | **fail** | Kotlin `2.4.21` resolved cleanly; **9/10 tests passed**, with one null-view failure in `focused()` at `TvNavigationTest.kt:41` |

### Per-entry deep audit breakdown (`50908670887`, 584 probes)

| Entry | Total | With sources | Statuses | Notable HTTP failures |
| --- | --- | --- | --- | --- |
| `anime-sama` | 52 | 52 | 26 pass, 26 attention | `anime-sama.tv` 404 (52) — expected guessed slugs/missing editions |
| `anime-sama-uqload` | 52 | 48 | 24 pass, 24 attention, 4 not-tested | `anime-sama.tv` 404 (52) |
| `anime-sama-voe` | 52 | 14 | 4 pass, 36 attention, 12 not-tested | `jeremyparticipantanything.com` 302 (24), `anime-sama.tv` 404 (52) |
| `anime-sama-smoothpre` | 52 | 10 | 2 pass, 9 attention, 41 not-tested | `anime-sama.tv` 404 (52), `catalog.nuvio.tv` 0 (1) |
| `anime-sama-other` | 52 | 2 | 38 attention, 14 not-tested | `teresapoliticallearn.com` 302 (32), `anime-sama.tv` 404 (52) |
| `anime-sama-vidmoly` | 52 | 0 | 52 not-tested | `anime-sama.tv` 404 (52) |
| `french-yablom` | 18 | 18 | **18 pass** | — |
| `french-frembed-hosts` | 32 | 20 | 32 attention | `frembed.cv` 404 (12) |
| `movix-tv` | 68 | 38 | 2 pass, 66 attention | `api.movix.cash` 403 (80), `api.movix.dog` 403 (76), `api.purstream.id` 403 (62), `api.movix.ninja` 403 (60) |
| `nakios-tv` | 38 | 4 | 38 attention | `vidzy.org` 404 (74), **`purestream.cc` 502 (22)**, `luluvid.com` 0 (8), `vidzy.cc` 0 (8) |
| `french-movix-catalogues` | 62 | 0 | 32 attention, 30 not-tested | `api.movix.dog` 403 (168), `api.movix.cash` 403 (168), `api.movix.ninja` 403 (60) |
| `french-movix-extra` | 44 | 0 | 44 attention | `api.movix.dog` 403 (74), `api.movix.cash` 403 (74), `api.movix.ninja` 403 (44) |
| `french-vodix` | 10 | 0 | 10 attention | `api.movix.dog` 403 (10), `api.movix.cash` 403 (10), `api.movix.ninja` 403 (10) |

Observed host extractions: `uqload` (108), `ansembed` (94), `voe` (38),
`sharecloudy` (18), `smoothpre` (12), `lulu` (4), `sendvid` (3). Not observed
live in this sample: `dood`, `dropload`, `mixdrop`, `seek`, `streamwish`,
`vidara`, `vidmoly`, `vidzy`. Unsupported hosts: none.

## Open findings investigation

### 1. Ani.pm Beta partial recovery & Apothecary S3E1 plugin test

The dated [18 December outage report](anipm-beta-2026-12-18.md) is kept untouched
as history. Direct checks of `/api/anime/beta-server/{anilistId}` on both
`ani.pm` and `anipm.pk` plus CI runs (`50908670887`) confirm further recovery:

- **Hunter × Hunter (`11061`):** `available: true`, 148 episodes on both domains;
  `hunter-72-beta` **passes** on both AIOmetadata and Xperience (JA/EN audio, EN
  sidecar captions, HTTP 206 media sample).
- **Apothecary Diaries S2 (`176301`):** `available: true`, 24 episodes on both
  domains; `apothecary-2-1-beta` returns 1 playable stream on both adapters
  (JA/EN audio, EN/FR sidecar captions, zero media/audio/caption failures;
  flagged only because expected FR audio is absent).
- **Apothecary Diaries S3 (`195516`):** `available: true`, 11 episodes on both
  domains. **Tested directly through the compiled `sources-en-anipm-beta`
  bundle** (public fixture metadata for TMDB `220542` S3E1 → AniList `195516`
  ep 1, mapping revision `ff15f33f77033759`):
  - **Mobile:** **pass** — 1 source, `1080p`, `type: "hls"`, `format: "m3u8"`,
    9 requests (`1.8s`), `EN_BETA_STATUS: ready`, `ja`/`en` audio both `ok: true`,
    `en`/`fr` sidecar captions (4/4 `ok: true`), HTTP `206` media sample (`1024` B),
    zero HTTP failures or origin changes.
  - **TV:** **pass** — identical verified result (9 requests, `1.22s`).
  - FR audio is not present on this S3E1 Beta stream (JA/EN audio + EN/FR captions
    only), consistent with S2E1 and Your Name.
- **From Far Away (`209463`):** `from-far-away-1-1-beta` **passes** on both
  adapters.
- **Your Name (`21519`):** `your-name-beta` returns 1 playable stream on both
  adapters (JA/EN audio, EN/FR sidecar captions, missing FR audio).
- **Jujutsu Kaisen S1 (`113415`):** still `available: false`, `off: true` on both
  domains; `jjk-1-1-beta` returns 0 sources.

[docs/sources-en.md](../sources-en.md) has been updated to reflect this current
availability note while keeping the 18 December report as history.

### 2. Movix, `movix.rest`, Purstream Referer, and `purestream.cc`

- **Runner-specific Movix/Vodix 403s:** `api.movix.dog`, `api.movix.cash`, and
  `api.movix.ninja` returned Cloudflare HTTP `403` from both the Actions runner
  and this evaluation VM (while `movix-tv` still returned links in 38/68 runner
  probes via fallback). Per policy, these remain classified as an access issue
  rather than a broken API migration.
- **`movix.rest` tested through the actual unchanged `nakios.js`
  `catalogueFallback`:**
  - `https://movix.free` issues a `301` redirect to `https://movix.rest/`.
  - Direct `catalogueMirrors: ["https://movix.rest"]` tests (public TMDB
    metadata stubs, all catalogue/player/media requests live):
    - **The Dark Knight (`155`):** `1` playable source (`1080p` VF, Lulu/`livavid.sbs`),
      **`media_ok: 1/1`**, 6 requests (8 advertised, 3 supported, 2 distinct, 5 unsupported).
    - **Le Voyage de Chihiro (`129`):** `1` playable source (`720p` VF, Lulu/`livavid.sbs`),
      **`media_ok: 1/1`**, 7 requests (8 advertised, 3 supported, 3 distinct, 5 unsupported).
    - **The Matrix (`603`):** identical inventory to `movix.free` (8 advertised,
      3 supported, 5 unsupported; 0 playable because `luluvid.com` status 0,
      `vidzy.org` 404, Dood 0 sources).
    - **The Flash S1E1 (`60735`) & The Office S1E1 (`2316`):** identical outcomes
      to `movix.free` and `nakios.live`.
  - In the full 584-probe deep audit, `movix.free` still returned **12**
    inventories with **0** HTTP failures (redirects followed). Switching
    `catalogue.mirrors[2]` from `movix.free` to `movix.rest` is verified safe
    to save a 301 hop on the next FR config release; it was **not** changed in
    this docs-only pass so engine 16 (`c98d36c`) stays aligned with `main`.
- **Purstream playback Referer (`purstream.club`):** Kept **unchanged**.
  `https://purstream.club` returns `301` to `https://purstream.wiki/`, whose
  `/api/status` reports `"domain": "purstream.now"`. Direct GET to
  `https://purstream.now/api/v1/stream/603` returned `200 text/html` (SPA
  fallback, not a JSON API) and `api.purstream.now/api/v1/stream/603` returned
  `404`. Wait for a real playback test confirming a replacement Referer before
  changing `purstream.playbackSite`.
- **`purestream.cc` fallback coverage assessment:** Currently adds **no useful
  coverage**. In the 584-probe deep audit it recorded **`0` inventories, `0`
  `match: none` responses, and `22` HTTP `502` failures** (Cloudflare). It is
  absent from the `https://nakios.org/` directory (which lists `nakios.info`,
  `nakios.live`, `nakios.org`). In direct `catalogueFallback` tests it added
  **+2 extra requests** before reaching `nakios.live` (7 vs. 5 on Matrix, 4 vs.
  2 on The Office). Recommendation: consider removing `purestream.cc` from
  `catalogue.mirrors` in the next FR config release if 502 persists.

### 3. Android TV CI rerun (`49978174100`)

The single rerun of `tv-navigation` (job `157147398581`) resolved
`org.jetbrains.kotlin.jvm:2.4.21` cleanly without any dependency change, built
and installed the APK + test APK, and executed all 10 instrumentation tests:

- **9/10 tests passed.**
- **1/10 failed:** `TvNavigationTest.remoteCanCreateEnAddonChooseManifestAndSaveWithoutRotatingAnimeUrl`
  had a null-view failure in `focused()` at `TvNavigationTest.kt:41`
  (`NullPointerException: Attempt to invoke virtual method 'boolean
  android.view.View.hasFocus()' on a null object reference`). Timing is a
  likely cause; the logs do not establish that it is emulator-specific. The
  Dec 17 Kotlin `2.4.21` resolution error did not reproduce.

## Local offline checks & engine integrity

Executed locally on `3a2dd3f` (unchanged by these docs-only edits; `check-docs`
and `npm test` re-run after edits):

- `npm test` (`build.cjs --check`, `check-docs.cjs`, `node --test tests/*.test.cjs`): **536/536 pass**.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: **124/124 pass**.
- `python3 scripts/quickjs_check.py --all --runtime both`: **passed on both Mobile and TV**.
- `./gradlew :core:test --console=plain`: **57/57 pass** (2 non-blocking
  `ResponseBody.create` deprecation warnings in `HostedEnginesTest.kt:203,255`).
- `hosted-engines/stable.json`: **engine 16** (`api: 2`, `minApp: 10`,
  `revision: c98d36ce1af6`) RSA-SHA256 signature `Verified OK` and **9/9**
  immutable file SHA-256 hashes match local `main`.

## Tracked separate follow-ups

- Add a permanent Apothecary S3E1 Beta case to `config/sources-en-maintenance.json`
  (outside PR #14).
- Investigate and harden the null-view failure in `focused()` at
  `TvNavigationTest.kt:41` (outside PR #14).

## Still needs a real device or user network

- Physical Android phone/TV playback (ExoPlayer/libmpv, audio switching,
  captions, seeking, remote navigation, reboot/battery/ngrok behavior).
- Movix, Vodix, `movix-catalogues`, and `movix-extra` live discovery and media
  playback from a non-runner/residential network (avoiding Cloudflare 403s).
- Playback test confirming whether `purstream.club` Referer should change to
  `purstream.now` or remain `purstream.club`.
- Confirmation on retiring `purestream.cc` (currently Cloudflare 502) and
  shipping the verified `movix.free` → `movix.rest` config update in the next
  FR release (with signing/publishing only on explicit instruction).
- Apothecary S3E1 Beta playback on a physical phone (including checking whether
  lack of FR audio matches the website player) and future recovery of JJK S1 Beta.
- Upstream Cinemeta TVDB episode ID gap for TMDB `279246` (batch-release backup
  control) and VOE/other redirect-limit diagnostics in the Python test client.

Sanitized summary snapshot: [tests/evidence/maintenance-2026-12-21.json](../../tests/evidence/maintenance-2026-12-21.json).
