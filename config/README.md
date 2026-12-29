# Distribution catalogue

`distributions.json` identifies native and + manifests on main. Both profiles use
these shared endpoint policies and editable `src/`; published bundles are generated.
See [architecture](../docs/architecture.md) and [handoff](../docs/handoff.md).

# Provider configuration

Edit **[endpoints.json](endpoints.json)** to change Sources FR domains or its
minimum resolution. The dedicated **Anime-Sama** plugin has its own
**[anime-sama.json](anime-sama.json)** for its home origin, editions, metadata
endpoints, browser User-Agent and lookup limits. Shared video-host domains remain
in `endpoints.json`. The build embeds configuration, including on TV 1.0.0;
no settings gear or account-settings synchronization is needed.

That applies to compiled domain/policy settings. Preview's private AIOmetadata
episode settings are separate, required per tested series entry and not compiled
into the public bundles. See the [Preview setup](../docs/aiometadata.md).

For maintenance, [maintenance.json](maintenance.json) defines audit sample titles
and integration ownership; it is not shipped configuration. The audit expands
the mirrors/directories in `endpoints.json` without copying their domains. See
the [Codex Cloud debug workflow](../docs/maintenance.md).
Anime cases can include `episode_reference` with an expected source group and
array index: the audit checks every selected edition, so playing the wrong episode
cannot pass just because it returns media. These reference coordinates are test
expectations; they are never included in the generated plugins.
The `jjk-api-cinemeta` reference belongs to Sources FR's `movix` provider and
diagnoses backend layout/availability separately from the dedicated Anime-Sama
seasonal references. Artwork checks remain manual; see the linked investigation.
The `jjk-custom-seasonal` and `jjk-custom-continuous` references belong to
`movix-extra`. Its seasonal case verifies the Custom adapter's exact mapping
event; a playable different episode does not pass that check.
The isolated mapping integration's `cases` restriction selects its seasonal
reference during the default deep audit, so a healthy movie cannot skip that path.

Anime-Sama's `metadata.nuvioCatalog` is the primary catalogue and
`metadata.cinemeta` supplies alternate seasonal lists through an explicit IMDb
correspondence when a requested season is absent. Keep the configured metadata
origins separate from the Anime-Sama site address. No per-title season lengths
or merge setting are required; see the [layout diagnosis](../docs/investigations/anime-season-layouts.md).

## Minimum resolution

```json
"streams": {"minimumResolution": 720}
```

Known quality tiers below 720p are removed from the final result list. Exactly
720p and higher stay. Unknown resolution stays, without a resolution label.
Use `1080` for a 1080p minimum or `0` to disable filtering.

This minimum applies to **Sources FR only**. Anime-Sama must keep its own
`minimumResolution: 0` and `targetSources: 0`: retain old, low-resolution anime
and attempt every published host/edition within its own budget. Its defaults
are 64 requests, 45 seconds checked between requests and four host workers.
See the [dedicated plugin guide](../docs/anime-sama.md).

Filtering happens after the existing HLS metadata read, so measured resolutions
override filename/API hints. An adaptive master stays if its highest advertised
video tier meets the minimum; its original renditions/audio/subtitles remain
available. This filter does not force the player to stay above a bitrate or
resolution during playback or download MP4 metadata. Filtering now participates
in fallback and host selection: discarded sources lead to another candidate or
backup within the same request/time budget.

## Result selection and speed

`selection.targetSources` defaults to **3** qualifying alternatives per host-list
provider. It is a target: a completed batch or a host returning multiple variants
may yield more. Unknown resolutions count because they are intentionally kept.
Failures and filtered links do not count. VF/MULTI and VOSTFR candidates are
given opportunities before stopping on the target.

`selection.hostPriority` lists preferred host families, fastest/reliable first.
Direct media is always considered first. These are configurable preferences,
not a claim that every current file on a host works. `limits.hostConcurrency`
defaults to **3**; requests within TV 1.0.0's synchronous bridge still serialize.
`limits.requests` (**24**) and `limits.elapsedMs` (**45000**) bound each provider
lookup between native requests. No timer or cancellation support is assumed.
The previous six-host and three-backup attempt caps have been replaced by this
result target and request/time budget.

Final display order is separate from extraction priority: highest resolution
first, then MULTI/VF/VOSTFR/other at each resolution, with unknown resolution
last. `src/common.js:presentStreams` supplies this policy to both plugins after
metadata/validation and filtering. All results receive composable invisible Unicode priority
prefixes to preserve their order through Mobile's alphabetical label sorting.
This adds no requests and does not change fallback, candidate selection or limits.

A result needs a readable HLS playlist to qualify. Network errors, timeouts,
failed HTTP responses and non-playlist bodies exclude that link for this lookup;
they do not satisfy the source target or suppress a configured backup. A valid
playlist with unknown resolution still stays. Subsequent lookups retry fresh
source data; there is no permanent CDN blacklist or production DNS dependency.

## Domain fields

| Field | Change when |
| --- | --- |
| `catalogue.vidzy` | The Vidzy TMDB lookup site changes |
| `catalogue.mirrors` | Nakios, Purestream CC or the Movix Free HTML mirror changes domain; list preferred sites first |
| `catalogue.directories[].url` | A current-domain reference page changes |
| `catalogue.lulu` | A LuluStream/Livavid player origin or entry alias changes; inspected before catalogue selection |
| `purstream.wrapperApi` | The wrapper API changes |
| `purstream.wrapperSite` | The wrapper site's Origin/Referer changes |
| `purstream.directApi` | The direct API changes; retain its `/api/v1` path |
| `purstream.playbackSite` | The API media player's Referer changes |
| `purstream.status` | The direct API's current-domain status endpoint changes |
| `movix.directory` | Movix's official current-address directory changes |
| `movix.mirrors[].api` / `.site` | A known fallback Movix API/site origin changes |
| `movix.sites` | Known Movix website fallbacks change; used if directory/site recovery fails |
| `movix.catalogues` | Choose/order public catalogue adapters: `wiflix`, `fstream`, `coflix` |
| `movix.extra` | Active extra adapters: `custom`, `omega`. `swiftflow` remains dormant for explicit development audits; disabled in shipped defaults |
| `episodeMapping.inputCatalog` | Incoming numbering: `auto` (reject ambiguity), `cinemeta`, `nuvio-catalog` or `disabled` |
| `episodeMapping.catalog` / `.cinemeta` | Public metadata origins used for verified episode correspondence |
| `episodeMapping.targets.<backend>` | Backend's verified target: `nuvio-catalog`, `cinemeta`, or `native` (no remapping) |
| `frembed.base` | Frembed changes domain |
| `yablom.mirrors[].site` | A Yablom/Xatobam/Trimav origin changes; list the preferred site first |
| `yablom.defaultLanguage` | Default catalogue hint: `VF`; use an empty string to leave unlabelled entries without a language. Explicit VOSTFR and measured audio override this hint |
| `yablom.mirrors[].search` | Optional verified POST search route, including its entry folder; update alongside `site` or remove it for automatic entry discovery |
| `yablom.directories[].url` | The branded address page or independent FMHY recovery directory changes |
| `hosts.<family>` | A supported player's domain changes, including Vidzy |

Use HTTPS URLs for site/API fields. Host patterns contain only domains, such as
`vidzy.cc`, or domain stems such as `voe.*`; omit scheme and path there.

Shared recovery defaults to **auto** input. Nuvio does not forward the selected
metadata provider. Auto compares both catalogues and rejects overlapping
coordinates describing different episodes; select the actual input catalogue
explicitly for that case. Backend policies are independent; unverified layouts
stay `native`. Original lookups and useful backups precede new late retries.
Only confirmed missing regular episodes permit verified retries; pending/empty
inventories or broken media do not. Unique titles, release times within 24 hours
and explicit series correspondence must agree. No title-specific offsets or
season lengths are configured. `movix.customEpisodeRecovery` moved to root
`episodeMapping` in 1.8.7; native `customEpisodeRecovery: false` still works.
See [target defaults, protocol and failure map](../docs/episode-mapping.md).
Changing a domain within a host family uses the same resolver protocol. A new
host with a different protocol needs its own adapter.

Frembed's default is `https://frembed.blog`, confirmed on 29 December 2026 by
the old `.cv` origin's redirect and matching movie and episode API records. Requests
through the retired origin retain an old Referer and receive
`Access denied - Invalid Referer`; direct current-origin requests succeed.
Update `frembed.base` so the API URL, Referer and premium-grant Origin change
together. Update any explicit `frembedBaseUrl` settings override as well. Validate
actual host inventories and ordinary grants; an HTTP 200 home page is
insufficient. No permanent Frembed current-address status API is verified.
The `frembed-domain` fixture covers this boundary on both literal runtimes.

Yablom's secondary catalogue moved again from `purdav.com` to `zagziv.com` on
10 December. The old origin announces the successor; its published entry exposes
POST `/65b2ee4/home/zagziv`. Keep the site/search pair together. The new card/detail
markup is parsed alongside legacy pages; explicit title/year and per-card poster
binding remain required. This refresh does not add a healthy-path discovery read.


VOE's rotating aliases can also be identified from the final player page's host
branding (`VOE | ...` or `Watch filename - VOE | ...`) and decoded with the same
F7 resolver. A missing VOE result with a successful embed HTTP response can mean
that branding or encoding changed; inspect `src/resolvers.js` before adding one
short-lived alias to the domain list. Bleach S1E1 is an audit reference for this.

Catalogue player buttons with an unrecognized origin can be excluded before the
resolver fetches their page. A working redirect alone cannot rescue such an
entry. On 18 October 2026, the first-party Matrix and Hunger Games pages published
`luluvid.com`; Matrix redirected to the supported `luluvdo.com` JWPlayer. The
alias is now in `catalogue.lulu`. Before adding future aliases, verify the actual
button, redirect and expected player protocol. Preserve the final player's
Referer. An unavailable file on the same alias is still unavailable. The native
`lulu-alias` fixture and Node regression cover recognition, deduplication,
redirect headers, measured quality and the untouched master URL.

The `purstream` section deliberately includes Movix and Purstream domains:
Movix's `/api/purstream` endpoint wraps Purstream's sources, while `directApi`
provides recovery. `wrapperSite` is used for API requests and `playbackSite` for
media Referer headers; the latter is not a current-website discovery field.
On 17 October 2026, the status service advertised `purstream.sh`, both `.id` and
`.sh` APIs worked, and the Matrix wrapper/direct responses shared the exact same
media URL. The configured `.club` page served the official wiki. See the
[relationship and failure evidence](../docs/investigations/movix-purstream.md).

The healthy numeric-ID API remains `https://api.movix.dog`. The configured
website fallback is `https://movix.miami`, whose first-party bundle names
`api.movix.miami` (17 November evidence). These API and website roles are
separate; recheck first-party migration evidence before changing either.
College and Cash serve the same application, so they are recovery origins, not
duplicate normal providers. On endpoint failures, discovery reads the official
site's first-party bundle for literal API origins without executing the bundle.
It adds no preflight to healthy calls and caches only endpoint metadata for ten
minutes. Structured missing-title/pending responses and rate limits do not trigger
domain changes. The direct API's status fallback is also lazy and validates its
returned domain before use. Media/grant URLs are never cached across lookups.

Yablom's current fast path is Xatobam, then Trimav on endpoint failure. Dokimov
and Pirvab explicitly announce Trimav as of 14 November 2026. Both its
site and POST search shortcut were verified before replacing the old backup.
The working Xatobam path stays first. Its
configured search route avoids two landing/home requests on healthy lookups.
If that route fails or stops echoing the search query, entry/form discovery
recovers the folder without guessing it. Domain announcements, known mirrors,
the branded `yablom.com` address page and finally FMHY provide recovery hints;
every discovered site must pass the same search/film validation. These hints are
not a permanent official domain API. Verified addresses alone can be cached for
30 minutes within a reused JS context. Missing films, filtered streams and failed
players never cause duplicate searches across equivalent mirrors.

## Publish a change

1. Edit the relevant config/source, and update its maintenance notes and tests.
2. For Sources FR, bump `package.json`, `manifest.json` and its scraper versions.
   For Anime-Sama, bump `plugins/anime-sama/manifest.json` and its scraper version.
   Shared production changes require releases of both affected plugins.
   Sources EN uses its own `plugins/sources-en/manifest.json` versions; do not
   bump FR’s package version for an EN-only change. Data-only daily updates and
   documentation changes do not need a plugin release.
3. Run `npm run build`, `npm test`, both native wrapper suites and affected live checks.
4. Commit config, source, versions, docs and generated bundles, then push.
5. Refresh the affected repository in Nuvio on the phone and TV. Anime-Sama has
   its own install URL; it is absent from the Sources FR manifest.

The build validates endpoints and the minimum, and CI rejects outdated generated
bundles. Edit source/config files; the next build replaces generated providers.

`seek.redirectHosts` lists verified target origins for Seek’s public migration
(currently `turboembed.com`). This is a controlled redirect allowlist, not a
global claim of direct TurboEmbed URL support. Verify the first-party mapping
protocol before changing it; framing/route/schema repair lives in `src/seek.js`.

The third HTML catalogue mirror is now `movix.free`. The previously configured
`movix.zip` redirects search and title routes there (verified19–20 November2026).
This is separate from the Movix `.dog`/`.miami` API integration. Keep the
`catalogue.mirrors` order; this update changes only the third fallback origin.
Validate matched film/year and episode pages before another address change.
See [current maintenance](../docs/investigations/maintenance-2026-11-20.md).
# Sources EN Preview configuration

`sources-en.json` owns Ani.pm/Settlar origins, allowed media hosts, the compiled
baseline mapping revision/base, ani.zip/TMDB endpoints and its independent budget.
Runtime lookups read `data/current.json` then one immutable revision shard; the
baseline is only for delivery/schema failures, never missing rules or conflicts.
The daily workflow publishes validated data only to Preview, without a plugin
version bump. Changing the compiled baseline requires rebuilding/versioning EN.
Its minimum is zero; it does not inherit Sources FR's 720p threshold.
`sources-en-maintenance.json` owns installed-entry references and failure modes.
See [Sources EN](../docs/sources-en.md) before updating the data or domains.

## Xperience Preview input

The explicit `inputMetadataAdapter` setting defaults to `aiometadata`; choose
`xperience` only for that addon. `inputMetadataProvider` declares actual TVDB/TMDB
order or verified `auto` matching for mixed FR/Anime-Sama profiles (not EN); `aiometadataSavedManifestUrl` and `xperienceManifestUrl` hold independent private
slots selected by `inputMetadataAdapter`; `aiometadataIdType` retains the query
namespace. The old shared `aiometadataManifestUrl` is read only when neither
dedicated slot has ever been saved. Empty active slots never fall back to the
other addon or the legacy value. These are private per-entry runtime settings, never
compiled configuration. See [setup and identity guards](../docs/xperience.md).

`maintenance-preflight.json` is development-only: deployed Movix frontend
fingerprints/service/API observations and our own daily mapping execution SLA.
It is never compiled into production bundles and does not query Movix's public
repository. Review changes manually before updating its baseline; inventory
membership is not source implementation, episode-order or playback approval.

27 November: `purstream.org` is now a domain-sale page. It is removed from
`catalogue.directories`; direct `purestream.cc` and the working `nakios.org`
labelled-table directory remain. No unverified substitute address is configured.

21 December: `purestream.cc` is removed from `catalogue.mirrors` after fresh
checks and deep audit `50908670887` confirmed Cloudflare HTTP `502` on all
routes (`0` inventories, `22` failures), absent from `nakios.org/`. Remaining
mirrors (`nakios.live`, `movix.free`) preserve coverage. `movix.rest` matches
`movix.free` on movies (`Dark Knight` `1080p`, `Chihiro` `720p`) and TV
inventories, but `movix.free` is retained until a playable TV episode can be
confirmed live. `purstream.playbackSite` (`purstream.club`) stays unchanged.

Coflix's episode target stays `native`: FR+beta29 may execute its standard query
only for a separately proven same-coordinate TMDB input. No target change to
`nuvio-catalog` or guessed TVDB alternate numbering is introduced.

`source-domains.json` owns the per-family/entry public-address field allowlist.
`src/source-domains.js` supplies validation and non-mutating effective settings;
Sources Host packages the same schema for its editor. See [safe domain overrides
and resets](../docs/source-domains.md). Never add private metadata/key/token fields
to this allowlist. EN overrides only the Ani.pm website/API, not player trust origins.
