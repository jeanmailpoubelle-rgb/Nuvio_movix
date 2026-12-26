# Normal maintenance — 26 December 2026

The checkout was fast-forwarded to `ead3328e1ecc13e6112df0e9dfcba8c8b3565a90`
before the [normal audit](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/52016666600).
The workflow uses the smoke profile on both Nuvio wrappers and includes the
new video startup jobs. Its offline gates passed.

- The 13 installed-entry shards covered 64 probes. They recorded 14 passes,
  36 attention rows and 14 untested rows. Twenty-two probes returned at least
  one readable media sample. Anime-Sama's main entry and Uqload passed all
  six controls each. Both Yablom controls passed. Runner-side HTTP denials
  affected several French entries. Media samples are not device playback.
  The separate native controls also recorded 14 passes, 36 attention and
  14 untested, with 22 returning links. The workflow summary merged all shards.
  The live and preflight findings left the overall workflow red.
- A workspace Interstellar recheck found a SeekStreaming edge case: HEAD
  returned 405, so the current guard kept the link. The audit's GET then
  returned a complete 72-byte image with HTTP 206. This is a startup failure
  on the returned link. A narrow follow-up should preserve healthy 405
  cases while checking for complete image responses.
- The [scheduled mapping run](https://github.com/jeanmailpoubelle-rgb/Nuvio_movix/actions/runs/51943119980)
  completed validation, regression gates, publication and legacy URL refresh.
- Both Vodix and Coflix configured proof suites passed 12 of 12. The batch
  release control verified all 12 Nuvio Catalog mappings. Its Cinemeta backup
  and live source checks still need attention.
- The deployed Movix scan flagged five changed frontend files. The service and
  API prefix lists are unchanged, as is the Vodix service fingerprint. Player
  and watch bundles now include updated viewport and previous-player preference
  code. The baseline alert remains visible pending a fuller review of the
  changed player behavior.
- All five published plugin manifests matched the audited checkout. Published
  engine 18 still verifies against the pinned key, with nine matching remote
  file hashes.

## Vodix playback

Public discovery from the workspace returned one Interstellar entry on
`vodix.top` from each of the three Movix APIs. No older stream was advertised.
Two fresh Interstellar resolver checks reached `vodix.top` but received HTTP
403 at different stages, including master retrieval. The Game of Thrones
S1E1 control returned a link but its child playlist read received HTTP 403.
The Actions startup controls also reported access denials during discovery,
including on the Frembed and Movix Extra controls. No Vodix video sample
decoded in this pass because media access was blocked. That leaves the exact
current Interstellar packaging unverified.

[Movix TV's December 17 change](https://github.com/movixstream/MovixOpenSource/commit/7120fc60f700d3c92a3fb85ec275529fc1a63524)
still documents and handles the extra bytes ahead of its MP4 extractor. No
corresponding handler was found in the checked public Nuvio player trees.
FR+ supplies a URL and headers and the client reads the media bytes. For a
stream with that packaging, a player-side fix or standard media served by the
provider is still required for direct playback. No verified alternate legacy
URL or plug-in-only repair was found. The HTTP 403s are a separate access issue.

## Sources EN+

Both Ani.pm domains advertise 148 episodes for Hunter, 24 for Apothecary S2,
12 for Apothecary S3 and 24 for Jujutsu Kaisen S1. Hunter Beta still produced
zero results on both configured adapters with `EN_BETA_MEDIA_ORIGIN_CONFLICT`.
The public Jujutsu Kaisen S1E1 fixture reproduced the same error. Both masters
referenced audio and video playlists on `vod.settlar.io`, outside the accepted
Beta path on `embed.settlar.io`. Do not widen the origin rule until the new
delivery path and its media are verified.

Additional public-fixture checks for Apothecary S2E1 Beta, Your Name Beta, and
From Far Away S1E1 Beta all mapped successfully and failed with the same
origin-conflict code.

Standard Your Name passed with Xperience. AIOmetadata returned no streams
with origin-change events after successful movie mapping, so this sample
does not identify a metadata mismatch. A public-fixture Standard control
passed with two sources.
