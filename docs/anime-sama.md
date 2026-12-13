# Dedicated Anime-Sama plugin

Phone Preview requires the personal AIOmetadata manifest in each tested
entry. Begin with ANSEmbed only and use the [diagnostic walkthrough](aiometadata.md).
Missing configuration is distinct from missing hosts; real streams show mapping
coordinates. All resolutions/editions remain eligible. Stable keeps native metadata without
a personal AIOmetadata requirement.

Anime-Sama+ **1.3.0-beta.26** / Anime-Sama **1.2.20** is a separate native Nuvio plugin. Its
manifest is `plugins/anime-sama/manifest.json`, independently installable from
Sources FR. No Anime-Sama scraper is added to Sources FR's root manifest.

The Preview [AIOmetadata input adapter](aiometadata.md) replaces the retired
Hunter-specific override. Source hosts, all resolutions and candidate coverage
remain unchanged. Input UI coordinates are translated before catalogue selection;
metadata identity must be verified and continuous source slots must be known.

Choose the stable or Preview URL in the [installation table](../README.md#install-or-update).
The following URL is **stable**, which requires no AIOmetadata configuration:

```text
https://raw.githubusercontent.com/jeanmailpoubelle-rgb/Nuvio_movix/refs/heads/main/plugins/anime-sama/manifest.json
```

Disable the original repository's Anime-Sama entry when using this copy. Both
retain the `anime-sama` plugin ID so source IDs/settings remain recognizable;
do not assume that Nuvio migrates or synchronizes settings across repositories.
Refresh the new repository on TV and phone, then reopen the episode's streams.
Enable all **six entries** for full source coverage. The legacy `anime-sama` ID
now selects ANSEmbed; added entries select Smoothpre, VOE, Uqload, Vidmoly and
other hosts/new aliases. One host entry can finish while another remains pending.
All entries use the same generated file; it dispatches on the native entry ID.
TV supplies `repository-UUID:entry-id`; Mobile supplies `manifest-URL:entry-id`.
Unknown nonempty IDs fail closed. An absent ID is a development-only aggregate
comparison; tests must also exercise every actual installed ID on both wrappers.

Entry names intentionally remain **Anime-Sama+** on this branch
(**Anime-Sama** on stable): Mobile sorts `scraper.name`
before labels, so host-specific names would override quality-first ordering.
Descriptions and the settings information identify the host; stream captions
retain the actual video host. Keep **group by repository** enabled for a single
Anime-Sama filter. TV's compact entry list may show identical names. Compiled
domain defaults work without a gear; Preview series still require private
AIOmetadata settings, which TV1.0.0 cannot edit. Settings belong to each entry individually:
copy a custom site URL, edition preference or source map to each added entry.
Neither account sync nor the shared bundle makes those settings shared.
The optional companion catalogue addon remains in the original repository. This
port supplies the native stream plugin; it needs no hosted helper or server.

## Result policy and presentation

There is **no minimum resolution**. Known 360p, 480p, 576p and higher sources
remain eligible; unknown resolution stays without a guessed HD/quality label.
Sources FR's separate 720p setting does not affect this plugin.

The visible heading follows `resolution · audio`, with provenance and host below and
no displayed numeric sorting codes. A leading invisible prefix retains the
composable priority of independently completed entries. Results sort
by resolution descending first, then MULTI/VF/VOSTFR/other at each resolution;
unknown resolution goes last. Nuvio Mobile alphabetizes plugin labels, so the
prefix preserves that order across independently completed entries. Its first
part ranks actual quality/audio and its second part is the original published
candidate ordinal. Since 1.2.1 these ASCII priority bytes are encoded as Unicode
VS1–VS16 variation selectors, which are default-ignorable and add no glyph or
advance. They are not bidi controls. Nuvio's ordinal lowercase String comparison
preserves their order; locale collation may ignore them and is not the app's
comparator. Unknown resolution remains last without a quality label;
nonstandard qualities also retain exact descending order. Equal entries retain discovery order.
Shared HLS inspection also recognizes exact full English LANGUAGE names such as
French/English, deduplicating them with ISO codes without inferring from track
count or NAME labels. This adds no requests.
This final presentation step adds no requests or source filtering. Since 1.2.4,
`src/stream-order.js` supplies the same priority/encoding helpers to both plugins;
Anime-Sama retains its existing candidate ordinal and identical presentation.
The harness exposes `visible_label(name)` and `label_priority(name)` for clear
diagnosis. Dedicated verifier reports retain a clean `display_name` and decoded
`sort_priority`, alongside the raw transported name. If an app update normalizes
away the prefix or changes its comparator, recheck that contract and both native
wrappers before changing the encoding. Do not restore visible technical codes.
The secondary line also retains the actual video host (ANSEmbed, Smoothpre,
Voe, etc.), as requested. The native adapter uses Nuvio's supported string caption
slot for the host; it does not invent a file size. VF1/VF2/VQC choices retain their
edition identity. HLS audio evidence can correct an upstream language hint.
VOSTFR identifies the source's subtitle edition and does not prove Japanese audio
or a downloadable caption track. Actual advertised captions use the shared
subtitle parser; burned-in captions are not invented as sidecar files.

Every published distinct host/edition candidate gets an opportunity in exactly
one installed entry, within that entry's own budget. Unassigned families and
rotating aliases join the fallback entry and use normal shared resolvers;
unknown VOE aliases still get branding/F7 detection. There is **no three-source target**, first-host-per-language
stop or mobile success-grace cutoff. Equivalent media mirrors within one host
and format remain fallback routes rather than duplicate UI choices. Different
editions or playback headers remain distinct. Deleted, unsupported, gated,
placeholder or inaccessible streams are not presented as working links.

Default bounds per entry are **64 requests** and **45 seconds checked between requests**.
The plugin uses **six host workers** after an ordinary native request returns a
promise, currently Mobile; synchronous/unknown bridges retain **four**. This is
capability detection without a preflight, not a binary-support or timer heuristic.
Native TV 1.0.0 HTTP still serializes and cannot be interrupted by JavaScript.

Mobile also has a **20-second cooperative per-host budget**, starting when that
candidate is dequeued. Further requests stop at that deadline, and an over-budget
native response is rejected before redirects, playlist reads or retries. Valid
results already completed by that host or other hosts remain eligible. The
entry's invocation still shares one request counter, original deadline and local caches.
Queued candidates continue when a worker is freed; no first-success/result-count
stop is added. Lowering this setting can omit otherwise playable slow hosts.

This is **not a hard HTTP timeout**. There are no JS timers or detached resolver
tasks. Mobile's native fetch cannot be cancelled through AbortSignal, and native
jobs can outlive a JavaScript timer race. An already-running call must settle;
an unresponsive host can still delay its own entry or hit Nuvio's own timeout.
Hard cancellation/early delivery needs an app-side bridge/runtime change.

`anime-selection` includes `scope`, `discovered`, `excluded`, `hostWorkers`, `hostBudgetMs` (zero for TV), and
`hostBudgetStops`. `anime-host-budget` records only host origin, edition and the
configured budget, never a signed URL. Host-budget stops and remaining unvisited
candidates are separate coverage gaps; neither is certified complete by the
verifier simply because another link plays.

Independent native contexts repeat metadata/title/edition discovery. There is
no hidden cross-context cache or new helper service. This costs more requests
than one aggregate lookup, especially when a title publishes only one host.
Media extraction is partitioned rather than repeated. First results can arrive
without waiting for another entry, but shared metadata/site failures can still
affect all entries. The fallback entry pools rare/unrecognized host families;
its candidates can still delay one another. Do not claim universal timeout
cancellation or physical Android latency from the development harness.

## Mapping support and limits

Continuous source seasons, explicit overall episode ranges and supported split
source groups are already handled. The open gap is unlabelled source seasons
whose boundaries differ and fall outside those paths—not different season counts
in general. See [AS-01 and its acceptance criteria](limitations.md#as-01--unlabelled-anime-sama-seasons-with-different-boundaries).

## Matching retained from the original plugin

The native mapping/parser logic is adapted from
[`Nuvio_anime_sama`](https://github.com/jeanmailpoubelle-rgb/Nuvio_anime_sama)
commit **f8605f146b1fb3118f04b36149239f0aa4de3e53**, version **1.0.6**.
It keeps TMDB/IMDb/Kitsu identities and episode suffixes, exact source title/alias
and year checks, sparse `epsN` positions, declared saga ranges and named specials.
Flattened catalogue seasons use actual canonical VOSTFR episode counts, so a
lagging VF dub or an intervening film cannot shift subsequent episodes. Missing
selected-language slots remain unavailable. Relative `as:ep:` IDs remain valid.

Metadata uses Nuvio Catalog first, then verified TMDB/Cinemeta/Kitsu paths as
appropriate. An app TMDB key is optional. Direct slug lookup remains a fast path
only after title/alias/year verification, with source search as fallback. Source
scripts are parsed as literals; downloaded JavaScript is never executed.

Since 1.2.2, an exact-title miss from Nuvio Catalog may fetch Cinemeta names
through its explicit IMDb ID and retry source matching once. Cinemeta must echo
that same identity; missing or contradictory IDs fail closed. This fallback
borrows names only, preserving primary dates, episode inventories and layout.
It does not strip articles, weaken ambiguity/year checks or add work to healthy
exact matches. The extra dependency is `metadata.cinemeta` and its identity/name
schema; `anime-alias-recovery` and `anime-alias-unavailable` expose its outcome.
See [Ace of Diamond and the focused checks](investigations/ace-title-aliases.md).

Since 1.2.3, exact external IDs in the source's `.oe-liens` section can establish
identity despite translated names. Only canonical HTTPS TMDB TV/movie and IMDb
title URLs on exact trusted hosts are read; unrelated links and nested season
URLs are ignored. A conflicting relevant ID rejects the page even if its text
matches. Numeric requests retain their input TMDB identity. IMDb recovery can
borrow Cinemeta's `moviedb_id` only through the same verified IMDb correspondence;
original episodes/dates stay untouched. External IDs require no extra network
requests. MAL/AniList links are not currently mapped. Source search still needs
to return the correct candidate: this is not an ID-to-slug index.

Since native1.2.20 / +beta25, the bounded alias-detail branch accepts complete
search sets of up to eight cards instead of four. The live English Attack on
Titan query returned five cards, so the old gate never inspected the correctly
identified source. Every candidate still passes the same identity/year checks;
multiple accepted details remain ambiguous, and larger sets are not scanned.
Healthy exact-name/slug matches add no requests. A newly eligible query can read
up to eight source details, reusing pages within its lookup and retaining the
global request/time budget. This changes source-title discovery, not episode
mapping. `tests/anime-external-ids.test.cjs` covers five/eight candidates, conflicts
and the nine-card bound. See the [maintenance guide](maintenance.md).

Continuous and seasonal requests can coexist for the same title. A complete
single-season catalogue establishes continuous numbering; its offsets use the
actual canonical source episode counts. A request for another season must have
metadata for that season. If Nuvio Catalog supplies only the flattened season,
its explicit IMDb ID is retained and Cinemeta is checked for the requested season,
including when Nuvio supplied a numeric TMDB ID. Valid primary metadata still
costs one request; this recovery adds one metadata request only when necessary.
Existing TMDB API/public-page fallback remains available for numeric IDs.

For Jujutsu Kaisen, continuous S1E25 and seasonal S2E1 now select the same source
slot; likewise S1E48 and S3E1. These are test observations, not production title
rules. No Jujutsu ID, 24/23-episode lengths or fixed season offsets are shipped
in the mapping code. Missing source seasons/episodes and selected-edition gaps
remain unavailable. See [the investigation and limitations](investigations/anime-season-layouts.md).

This recovery cannot identify every metadata layout when both expose the same
season/episode pair with different meanings (observed on Bleach and One Piece).
It does not change Sources FR's backend coordinates or the app's metadata-page
artwork. See the [Cinemeta follow-up diagnosis](investigations/cinemeta-anime.md)
before treating a missing image or unavailable primary video as a mapping bug.

The imported selectors use a bounded local HTML reader. There is no dependency
on Nuvio's DOM/Cheerio bridge, a browser, WebView or Node runtime packages.
Title, season and script reuse is confined to one `getStreams` invocation. A new
invocation fetches fresh player data; signed media URLs are not cached across calls.

Edition discovery now parses each HTML page once for both its actual script URL
and episode-label instructions. Matching's already parsed slots are reused for
extraction only when the edition path and complete script URL, including its
query, agree. Changed/absent scripts, failed cache entries and external `as:ep:`
references retain fresh script extraction. Sparse positions, named specials,
canonical VOSTFR counts and edition gaps follow the same mapping code as before.
No parsed catalogue or playback data is shared between separate lookups.

## Shared resolvers and validation

`src/resolvers.js`, `src/extractors.js`, `src/hls.js`, `src/media-validation.js`
and `src/mp4.js` are shared with Sources FR. ANSEmbed, Smoothpre, Sendvid and
compatible generic players join the existing VOE, Vidmoly, StreamWish and other
host families. The port does not keep a second independent VOE/JWPlayer resolver.
Host domains are edited in `config/endpoints.json` for both plugins. Unknown VOE
aliases are also recognized from the final page's host branding, including
`Watch filename - VOE | ...`; a filename merely mentioning VOE is insufficient.
The shared F7 decoder still has to parse the actual supported player payload.
Do not solve alias rotation by hardcoding one redirected media domain.

Anime-Sama retains HLS master plus healthy-variant validation, DASH validation,
host playback Referer/Origin/User-Agent and Sendvid's bounded MP4 placeholder
check. HLS masters with external audio/subtitle groups stay intact. A denied top
variant can use a validated lower child directly only when no external groups
would be discarded. Headers and signed query bytes are preserved. These reads
validate availability; they do not impose a resolution threshold.

TV **1.0.0** cannot supply binary response bytes. Sendvid's MP4 placeholder check
therefore remains unavailable on that app version; it is explicitly diagnosed
and skipped before fetching the Sendvid player. Capability is learned from an
earlier metadata/source response, without a new preflight. `transportSkipped`
in `anime-selection` counts these already-visited, ineligible candidates; it is
a subset of `attempted`, and does not hide remaining unvisited hosts. The plugin
neither reconstructs binary from corrupted text nor
omits that safety check to make a fake source appear playable. Binary-capable
mobile transports can validate Sendvid, rejecting known clips of ten seconds or
less. Discovery does not download full video files or segments.

## Configuration and build

Edit [config/anime-sama.json](../config/anime-sama.json):

| Field | Purpose |
| --- | --- |
| `baseUrl` | Current Anime-Sama home origin |
| `version` | Default edition: `all`, `vf` or `vostfr` |
| `minimumResolution` | Must remain `0`; no resolution filtering |
| `targetSources` | Must remain `0`; no source-count target |
| `hostEntries` | Stable manifest IDs mapped to disjoint known host families and one `other` fallback |
| `limits.requests`, `limits.elapsedMs` | Request and elapsed bounds per entry's invocation |
| `limits.hostConcurrency` | Workers for synchronous/unknown bridges; default `4` |
| `limits.mobileHostConcurrency` | Workers for a promise-returning native bridge; default `6`, maximum `8` |
| `limits.mobileHostBudgetMs` | Cooperative budget per active mobile host; default `20000`, bounded by `elapsedMs`; not a native HTTP timeout |
| `metadata.*` | Public metadata service endpoints |
| `userAgent` | Original plugin's browser User-Agent, preserved on host and media requests |

The plugin retains the original optional settings for site address, edition,
explicit source mappings and diagnostics. TV settings availability and account
synchronization depend on Nuvio; the compiled defaults work without the gear.
`sourceMap` retains the original JSON shape: keys such as `tv:12345` map to
`{"seasons":{"1":{"path":"/catalogue/example/saison1/","indexOffset":0,"languages":["vostfr","vf"]}}}`.
Movie keys use `{"group":"/catalogue/example/film/","index":0}`. These are
illustrative coordinates, not shipped mappings. Verify the actual source path,
array index and requested catalogue identity before adding an override.

Run `npm run build` to generate **both** plugins from this checkout. The small
local CommonJS bundler accepts repository-local modules/JSON only; no external
runtime imports are shipped. Never hand-edit either generated provider file.
Update each affected plugin's own manifest version and verification evidence
when publishing changes; a shared resolver change can affect both plugins.

## Measuring speed without dropping links

Use the deterministic comparison before committing an optimization:

```sh
.venv/bin/python scripts/benchmark_anime.py --baseline-ref HEAD --episodes 1000 --unique-players --repeats 7 --output reports/anime-benchmark.json
```

`HEAD` means the committed baseline against the current generated bundle. Supply
an older commit explicitly after publication. The benchmark runs both literal
native wrappers with synthetic HTTP responses, no network access or credentials.
It checks exact equality of returned playback data, headers, captions, ordering
and host/edition choices, plus complete selection and non-increasing request
counts. It includes one warm-up and reports wall time and process CPU separately;
timings are observations, not test thresholds or phone/TV speed guarantees.
Use `--episodes 1` for small scripts and `1000` for long catalogues. Follow with
fresh live episode/movie checks: this benchmark cannot measure host latency,
current media availability, physical decoding or real subtitle rendering.
The Mobile native callback now returns a promise as the app's `asyncFunction`
does. Live Mobile HTTP uses a bounded worker pool; only the interpreter thread
settles its promises. The harness drains pending native requests even if the
plugin returns early. TV stays synchronous. The local CPU benchmark explicitly
keeps deterministic synchronous HTTP; it does not measure scheduling speed.
Controlled Node bridge tests and a six-party HTTP barrier regression independently
verify host overlap, queued progress and bounded followups after a late response.
Python networking and scheduling are still not a physical Android benchmark.
The processing benchmark deliberately uses an empty native ID to compare the
unscoped engine. It does not certify installed dispatch by itself. Both literal
fixture suites also run every prefixed installed ID and compare their union to
the unscoped results, allowing only composable presentation prefixes to differ.
The live verifier runs all six entries independently, retaining each context's
logs, bundle snapshot/hash, completion time, selection and HTTP evidence. It
requires a complete partition and flags an entry failure even if other links play.

## What can break and how to debug it

| Boundary and symptoms | Repair locations | Focused verification |
| --- | --- | --- |
| Domain/entry changes; site or catalogue HTML fails | `config/anime-sama.json:baseUrl`; settings override | Fetch a known title and actual episode script from the verified new origin |
| TVDB episode ID absent and localized title cannot match; configured preview returns no links while native works | `src/input-metadata.js`; [AOT investigation](investigations/aot-preview-season4.md) | Exact IMDb stream ID plus unique date, foreign/ambiguous rejection; `aot-input` both wrappers and private metadata workflow |
| Metadata endpoints/schema/IDs or disagreement on season layout; S1 works but S2 returns no sources | `metadata.*`; `src/anime-sama/catalog-context.js` | Both numeric/IMDb requests, primary continuous versus secondary seasonal lists, explicit IMDb correspondence, unavailable/mismatched alternate metadata and long/truncated responses |
| Source HTML title/alias/group selectors change; empty/wrong season inventory | `src/anime-sama/pages.js`, `html.js` | Reduced real HTML fixture; aliases/year and website group order |
| Same series has different catalogue/source spellings; no links before player discovery | `catalog-context.js:sourceTitleAliases`, `native.js:resolveSelection`; `metadata.cinemeta` | `ace-diamond` audit and `verify_anime.py --case ace-1`; require explicit matching IMDb IDs, preserve primary episodes, reject ambiguity/year mismatch and keep healthy paths to one metadata read |
| External source identity stops matching or picks a different title/kind | `pages.js:detail` `.oe-liens`; `native.js:sourceIdentity`; Cinemeta `moviedb_id` | `aot-anime` audit, `aot-1` / `aot-imdb-1` verifier, `anime-identity` native fixture; exact origins, movie/TV separation, duplicate/conflicting IDs, unchanged episode coordinates |
| Episode DSL/script route changes; sparse slots or recap positions shift | `pages.js`, `js-data.js`, `url.js` | Safe literal arrays/calls, exact script/ref index, comments/holes and foreign-path rejection |
| Parsed discovery reuse selects stale/wrong data | `provider.js:version`, `streams`; `pages.js:episodePage`, `episodeSlotsFromPage` | Same path plus exact script query; changed/rejected cache and external-reference fallback; new lookups fetch fresh scripts/players |
| Flattened seasons/saga ranges change; wrong episode or missing VF | `episode-mapping.js` | Jujutsu E24/25 and E47/48; One Piece E1155/1156/1180; a delayed dub must not change offsets |
| Host domains/redirects/player encoding or title branding change; embed has no playable media | `config/endpoints.json:hosts`, `catalogue.lulu`; shared resolvers/extractors | Isolate a fresh source embed; inspect the final title/VOE F7 payload and compare every host/edition result |
| Manifest/variant/header changes; buffering, missing captions/audio or wrong quality | Shared HLS/media validation; native transport | Original master/groups, each relevant variant and actual sidecars; preserve signed bytes/headers |
| Uqload embed redirects to its homepage and returns a promotional clip | `src/resolvers.js:uqloadPromotionalAsset`, `resolveHost` | `uqload-homepage` native fixture, valid Uqload controls, shared Anime-Sama coverage; [diagnosis](investigations/uqload-promotional-clip.md). No duration/binary probe |
| Sendvid returns a placeholder or bridge lacks binary bytes | `src/mp4.js`, media validation, `src/anime-sama/transport.js` | Synthetic short/long MP4 prefix tests; TV must reject unavailable binary validation |
| Known text-only hosts waste lookup time | `provider.js:streams`; transport capability | TV skips only Sendvid's unusable player request; Mobile still validates/returns it. Check `transportSkipped` and published/attempted/remaining counts |
| Mobile stays at four workers or a synchronous TV is misclassified | `transport.js:nativeFetch`, `provider.js:streams`; `limits.mobileHostConcurrency` | Observe the actual native promise contract, `hostWorkers`, all healthy returned data and no new capability request; binary support alone is insufficient |
| A slow host retries too long, valid slow links disappear, or budgets multiply | `host-context.js`, `limits.mobileHostBudgetMs`; provider diagnostics | Hold one asynchronous request, finish the other candidates, advance its clock and settle it; assert no followup, fresh retry next lookup, shared 64-request/45-second limits and retained healthy choices. Pending native requests remain app-owned |
| Missing links after a successful host | `provider.js`; dedicated limits | Check published/attempted/returned/remaining counts and budget stop; never inherit Sources FR's result target |
| An entry resolves every host, duplicates streams, or resolves none after refresh | `host-groups.js:entryScope`, `config/anime-sama.json:hostEntries`; manifest IDs | Actual TV UUID/mobile URL prefixes, unknown-ID rejection, each entry's `scope/discovered/excluded/published`, and full union/partition on both wrappers |
| One entry's timeout hides unrelated links | Dedicated manifest; app's per-scraper collector | Hold ANSEmbed while other entries complete; confirm app merges their results even while the group is loading. Shared metadata/site outages remain a separate failure |
| Links group by host before quality, or ties jump when another entry arrives | Identical manifest names; `host-groups.js:entryRank`, `presentEntryStreams` | Merged app comparator: name then label; quality/audio priority plus original candidate ordinal, nonstandard and unknown qualities, stable ties and no leaked internal fields |
| Invisible label prefix renders, disappears in transport, or no longer sorts | `host-groups.js:sortPrefix`; app's `streamLabel` / `sortedForGroupedDisplay` | Decode with `label_priority`; compare `display_name`, exact JSON round-trip and ordinal lowercase order. Check rendering separately; a locale collator ignoring VS characters gives a misleading test |
| Host caption disappears | `src/anime-sama/streams.js` | Native serialized caption field, heading and quality/language fields on both runtimes |
| Wrong order or numbered labels stop preserving order in the app | `src/common.js:presentStreams`; provider's final return; Nuvio label mapping | Verify descending final resolution before audio groups, unknowns last, numeric padding, stable ties and unchanged host captions |

Domain changes must be validated against actual expected content, not a matching
name or HTTP 200. This port has no verified permanent Anime-Sama current-domain
status service; update the central default after first-party confirmation. A
metadata outage, absent edition, expired/deleted file, denied CDN or ambiguous
mapping is not automatically a parser bug. Keep these distinctions in reports.

The maintenance runner discovers both manifests through `config/maintenance.json`.
Its Anime-Sama cases use real anime instead of Nuvio's default Matrix test:

```sh
.venv/bin/python scripts/audit.py --provider anime-sama
.venv/bin/python scripts/audit.py --profile deep --provider anime-sama
.venv/bin/python scripts/audit.py --skip-offline --provider anime-sama --case one-piece
.venv/bin/python scripts/audit.py --skip-offline --provider anime-sama --case bleach
.venv/bin/python scripts/verify_anime.py --case bleach --runtime both --report reports/bleach.json
.venv/bin/python scripts/audit.py --skip-offline --provider anime-sama --case jjk-seasonal
.venv/bin/python scripts/verify_anime.py --case jjk-25 --case jjk-s2e1 --case jjk-48 --case jjk-s3e1 --runtime both --report reports/season-layouts.json
.venv/bin/python scripts/verify_anime.py --case jjk-s2e22 --case jjk-s2e23 --runtime both --report reports/jjk-late-season.json
```

Run Node tests, both literal native wrapper suites and maintenance tests after
shared changes. Record the original-plugin comparison, selected relative episode
paths/positions, source counts by host/edition, media/caption probes and request
impact. A passing sample does not certify every host/file or physical TV decoding.

The dedicated verifier rejects a budget stop or unattempted published candidates,
even if its returned subset plays. Inspect `anime-selection`'s published,
attempted, remaining and `hostBudgetStops` counts; missing or inconsistent selection evidence also
fails verification. Slow hosts can exhaust the existing time budget without a
parser defect. Recheck that title and distinguish incomplete discovery from a
returned stream's separate media failure; do not increase limits just to obtain
a passing report.

[Versioned implementation history](archive/anime-sama-history.md).

## Deferred player normalization — 9 November 2026

Stable1.2.13 and Preview1.3.0-beta.10 preserve all parsed episode positions and
labels, but normalize a slot's complete player list only when it is read. Mapping
can inspect season lengths and ranges without constructing every unused player's
URL. The resulting enumerable `servers` array is reused within that parsed page
only; new lookups and script revisions remain fresh. All hosts/editions, sparse
slots, headers and playback validation remain eligible and unchanged.

The controlled benchmark checks exact output equality, all healthy candidates and
unchanged requests on both native wrappers. Use `--unique-players` to give unused
slots distinct URLs instead of repeating a placeholder. Small seasons may show
little benefit; synthetic CPU savings do not predict network or Android latency.

What can break: slot access/materialization, enumeration/serialization, sparse
indices, alias normalization and source-local reuse. Keep the parser regression
that checks deferred work, every selected host, writable/serializable slot data
and fresh parses; retain the existing source mapping and installed-entry tests.
No request target, concurrency setting, timer, persistent cache or minimum
resolution changed. Sources FR's runtime workers were not modified by this work.

## Inline player-ID API — November 2026

Since November12, edition pages can publish literal `eps1`, `eps2`, … arrays
containing `lien:<id>`, `epsMeta` host hints and a page-local `epsJeton`, instead
of an external `episodes.js`. Both formats are supported. No page JavaScript is
executed. Mapping still uses complete sparse array slots and declared labels.

Only the chosen episode’s players are materialized. Host hints partition them
before requests, so each installed entry requests only its own IDs from the
configured Anime-Sama origin’s `/api/lien.php?j=<token>&l=<id>`, with the edition
page as Referer. A successful JSON `u` must be an HTTPS URL for the advertised
host (including existing Vidmoly normalization). Expired/absent/malformed or
foreign-host responses do not become playback links. There is no persistent
token/media cache, automatic timer retry or account requirement. A new lookup
reads a new page/token. Previously encoded `episodes.js` references can recover
from a confirmed404/410 through the same page/index.

New failure boundaries: literal assignment/schema changes, missing host hints,
token expiry, link-API routes/headers, JSON errors, response-host mismatch and
new host aliases. Repair `src/anime-sama/{js-data,pages,provider,url}.js`; domains
remain in `config/anime-sama.json`. `anime-link-unavailable` exposes only a safe
reason, never a token or returned URL. A playable alternative must not hide it
in maintenance reports. Legacy paths add no API requests; inline pages save the
external script read but add one link request per attempted host/edition. TV’s
Sendvid exclusion happens before that request. Limits/scheduling stay unchanged.

Verify `anime-inline` in `scripts/quickjs_check.py --all --runtime both`, the
`witch-inline-6` deep reference, movie/episode host partitions and the dated
[maintenance investigation](investigations/maintenance-2026-11-14.md).


The +beta26 [guarded AniBridge fallback](anime-mapping-fallback.md) recovers a
confirmed missing TVDB correspondence after the current route fails. Healthy
lookups and native metadata make no new requests; source-slot logic is unchanged.

## Website player names and inline VOE mirrors

The website's dropdown names are marketing labels, not a reliable host inventory.
On28 November, Apothecary S3E9 labels `ansembed.net` as Vidmoly and
`minochinos.com` as Earnvids. The plugin keeps actual resolved host names and
independent host entries; Vidmoly's website label may already be the ANSEmbed
result. A listed player is not proof that its current playlist can be read.

Native1.2.21 / plus beta27 accept an owned `/api/lien.php` response from a VOE
hint to an already configured VOE mirror (observed `voe.sx` to
`caseyseemavoid.com`). Only VOE receives this exception. Other/unknown families
retain exact advertised-host matching, and cross-family destinations fail closed.
The published hint still determines the independent entry; known mirrors remain
in VOE, not Other. Original signed URL bytes and media validation stay intact.

Maintenance case `apothecary-voe-inline-source-9` uses a validated direct source reference for
S3E9, zero-based index8; it deliberately bypasses input metadata. In this investigation Earnvids reached its media stage
but its CDN playlists returned503/502; no resolution minimum or metadata order
change was used to suppress or repair that availability failure.

## 12 December2026 — maintained origin `.tv`

Anime-Sama1.2.24 / +beta31 use `https://anime-sama.tv`. The optional
`animeSamaBaseUrl` override still binds catalogue, selected-episode `/api/lien.php`
and Referer to one origin. Each of the six entries has independent settings.
The default-domain switch must be off to use an override; leaving the field empty
or enabling defaults follows the maintained origin without erasing metadata.

The local migration check receives Cloudflare403 challenges on both old/new
origins, including Apothecary S3 pages. Do not equate this response with bad
metadata or claim playback is restored by the address change. No browser/challenge
execution or private-cookie workaround is added to the providers.
