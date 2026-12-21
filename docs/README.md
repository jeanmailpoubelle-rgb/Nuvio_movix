# Documentation map

Start with the root [installation overview](../README.md). `main` contains both native and + distributions generated from shared source. Reviewed 17 December 2026.
Current versions and copyable install URLs live in the root README; current limitations and
historical observations have separate homes.

| Need | Read |
| --- | --- |
| Architecture and distribution paths | [Architecture](architecture.md) |
| Contributor handoff and publishing | [Handoff](handoff.md) |
| Integrated Pixel HTTPS host and migration from Termux | [Setup and acceptance](pixel-integrated-host.md) |
| First Pixel remote trial using Termux and ngrok SSH | [Setup and acceptance](pixel-remote-trial.md) |
| Pixel hosting, HTTPS remote access and cross-network tests | [Full project plan](plans/pixel-remote-addon-host.md) |
| AniBridge versus current Anime-Sama mapping: multi-anime findings and fallback advice | [Comparison study](investigations/anime-mapping-routes-2026-11-26.md) |
| Anime-Sama+ guarded AniBridge recovery and daily table maintenance | [Fallback contract](anime-mapping-fallback.md) |
| Ani.pm Beta slow start with libmpv: timing and player comparison | [Startup investigation](investigations/anipm-startup-2026-11-26.md) |
| Open limitations and next work | [Limitations](limitations.md) |
| Personal manifest field and other-addon compatibility | [Adapter contract](aiometadata.md#what-the-personal-manifest-field-does) |
| Preview phone setup and translation | [AIOmetadata](aiometadata.md) |
| Xperience Preview settings and coverage | [Xperience](xperience.md) |
| Android-hosted Anime-Sama prototype, build and phone test | [Android host](../android/addon-host/README.md) |
| Dedicated anime plugin and host entries | [Anime-Sama](anime-sama.md) |
| Sources EN Phone Preview, Ani.pm and AniBridge mapping | [Sources EN](sources-en.md) |
| Provider and shared resolver inventory | [Providers](providers.md) |
| Domain, quality and budget configuration | [Configuration](../config/README.md) |
| Quality, audio, subtitles and runtime behaviour | [Playback](playback.md) |
| Stream display ordering | [Sources FR ordering](source-fr-ordering.md) |
| TV1.1.0 configuration delivery proposal | [Private TV setup design](investigations/tv-private-setup-design.md) |
| Native per-backend episode recovery | [Episode mapping](episode-mapping.md) |
| Measure processing/request improvements | [Performance](performance.md) |
| Debug, repair and verify integrations | [Maintenance](maintenance.md) |
| Development invariants | [AGENTS.md](../AGENTS.md) |
| Latest tested release | [Verification](../VERIFICATION.md) |
| Latest changes | [Changelog](../CHANGELOG.md) |
| Dated diagnoses and deferred research | [Investigation index](investigations/README.md) |
| Older release/implementation records | [Archive](archive/README.md) |
| Sanitized historical measurements | [Evidence](../tests/evidence/README.md) |

## Repository layout

- `src/`: editable production source; shared resolvers and metadata logic.
- `config/`: editable endpoints/policies and development audit inventory.
- `providers/`, `plugins/*/providers/`: generated, published artifacts. Keep their
  paths stable for installed clients; regenerate rather than hand-edit.
- `plugins/`: dedicated Anime-Sama, Sources EN and settings-only diagnostic manifests.
- `scripts/`: build, audit and verification tools.
- `tests/*.test.cjs`, `tests/test_*.py`: executable regressions.
- `tests/fixtures/`, `tests/helpers/`: synthetic inputs, literal runtime bridges
  and test support. These are not dated live reports.
- `tests/evidence/`: sanitized observations from dated live investigations.
- `docs/investigations/`, `docs/archive/`: diagnoses and versioned history.
- `vendor/`: licensed third-party code; retain attribution and licenses.
- `reports/`: ignored local output. Never publish raw responses, signed streams,
  credentials or personal configuration.

After documentation edits run `npm run check:docs`. When adding or changing an
integration, update the appropriate guide, limitations/failure modes and audit
coverage in the same change; follow the [addition checklist](maintenance.md#adding-or-changing-an-integration).

- [Hosted engine updates](host-engine-updates.md): authenticated releases, rollback and CI signing setup.

- [Sources Host0.3.0 implementation and checks](investigations/host030-2026-11-26.md).

- [27 November maintenance: complete scope, Vodix ranges and retired directory](investigations/maintenance-2026-11-27.md)

- [Source-domain settings and safe reset](source-domains.md): source overrides,
  per-entry defaults, preservation of credentials and Android editor behaviour.

- [29 November maintenance](investigations/maintenance-2026-11-29.md): safe domain
  controls, Frembed migration, full audit findings and delivery evidence.

- [30 November maintenance](investigations/maintenance-2026-11-30.md): deployed
  website review, daily mapping execution, live source checks and engine integrity.

- [Movix TMDB → Anime-Sama lookup investigation](investigations/movix-anime-tmdb-2026-11-30.md):
  measured discovery shortcut, mapping boundaries and an unshipped prototype.

- [4 December maintenance](investigations/maintenance-2026-12-04.md): Yablom mirror
  migration, full live scope and VOE test-client redirect-limit diagnostics.

- [6 December maintenance](investigations/maintenance-2026-12-06.md): full source
  audit, EN origin retries, daily mapping and reviewed website inventory.

- [10 December maintenance](investigations/maintenance-2026-12-10.md): Yablom
  redesign/backup repair, Ani.pm Beta shutdown and runner-specific API403 limits.

- [12 December Anime-Sama domain refresh](investigations/anime-sama-tv-2026-12-12.md):
  `.tv` default, override routing, engine15 and Cloudflare-blocked live checks.

- [17 December maintenance](investigations/maintenance-2026-12-17.md): Frembed `.cv`
  migration, exact Apothecary selection retry, engine16 and live-source limits.

- [21 December maintenance](investigations/maintenance-2026-12-21.md): full deep
  audit (`50908670887`), Ani.pm Beta recovery incl. Apothecary S3E1 plugin test,
  `movix.rest` fallback check, `purestream.cc` 502 assessment and TV CI rerun.
