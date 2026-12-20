# Overall maintenance — 20 December 2026

The [deep audit](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/50590708040)
checks stable and configured plugin paths with Nuvio's Mobile and TV runtimes.
The audited revision is `bf0d879`. The FR+/Anime-Sama+ matrix completed all 13
shards and merged 584 probes: 76 pass, 354 attention and 154 not tested.
206 probes returned sources. Attention includes rows with playable candidates
and failed siblings. The workflow recorded a failure for flagged live checks.

- **Daily mappings.** The [December 19 scheduled run](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/50478369266)
  passed validation, regression gates, publication and legacy URL refresh.
- **Sources EN+.** Both configured adapters verify all 19 episode mappings
  and pass all 14 Standard controls. Beta returns a stream for Apothecary
  Diaries S2E1 and Your Name on both adapters. Bounded video, Japanese and
  English audio, and French and English subtitles pass. These rows remain
  flagged because the expected French audio track is absent. Hunter × Hunter,
  Jujutsu Kaisen and From Far Away still have empty Beta results. Public status
  matches the partial recovery on both domains.
- **Frembed.** The mapped entry returned at least one verified media sample in
  20 of 32 probes. The remaining coverage includes empty or filtered results.
  Attention flags include unavailable sibling links and scoped API errors.
- **Anime-Sama+.** All 52 main-entry probes returned verified media. Half had
  separate upstream HTTP issues. The VOE entry returned verified media in 14
  probes, with test-client redirect limits affecting some of the other probes.
  Smoothpre and Uqload returned links in all 10 and 48 probes respectively
  where the hosts were advertised. Other returned links in two probes. Vidmoly
  had no matching advertised candidate in this sample.
- **Yablom.** All 18 live probes passed. The previous sweep had seven
  ShareCloudy failures.
- **Nakios.** Four of 38 probes returned sources. The same Vidzy and
  Purestream errors appeared in the previous sweep.
- **Movix and Vodix.** The three monitored API domains return HTTP 403 to the
  Actions runner. A direct, public Vodix discovery control returned HTTP 200
  on all three from the workspace. This verifies discovery reachability in that
  environment. Playback and the origin of the differing responses remain unverified.
  The main Movix entry still returned links in 38 of 68 runner checks. The
  separate Catalogues, Extra and Vodix entry checks returned no links in that run.
- **Configured FR+ mappings.** The dedicated Vodix and Coflix proof suites pass.
  The batch-release control still verifies the primary episode coordinates
  in all 12 S1E1/E4/E5 checks across both adapters and runtimes.
  The Cinemeta backup still lacks the official TVDB episode ID needed for
  independent verification. Source HTTP errors also affect live controls.

The deployed Movix scan surfaced five changed module fingerprints. Manual review
found updated bundle references, build metadata and HLS player code including
Android wake handling. The service and API-prefix inventories and the Vodix
service fingerprint match the previous scan. The reviewed scan now passes.

The independent native control report recorded 14 passes, 36 attention rows
and 14 host cases that were not advertised, with sources in 24 of 64 probes.

All 536 Node tests, 124 Python tests, generated-bundle and documentation checks,
and both literal runtime suites pass. Published engine 16's signature and all
nine immutable file hashes verify. This maintenance updates the monitoring
baseline and report. Playback on a physical Android TV remains untested.
