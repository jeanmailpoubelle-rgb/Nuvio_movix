# Movix TMDB → Anime-Sama lookup investigation — 30 November 2026

Recommendation: use this as a possible title-location hint after the existing
verified direct-slug attempt fails, before name/alias search. Keep the successful
direct path, our metadata/episode translation, fresh source pages and resolvers.
The research prototype is not shipped. No production bundle/configuration changed.
The [sanitized measurements](../../tests/evidence/movix-anime-tmdb-2026-11-30.json)
retain the baseline hash, samples and selected source coordinates.

## Public interface and coverage

The [documented API](https://github.com/movixstream/MovixOpenSource/blob/main/API/Mainapi/README.md#source-anime-anime-sama)
responds at `https://api.movix.chat/anime/tmdb/{tv|movie}/{id}`. All eight sampled
titles returned a source title: Jujutsu Kaisen, Hunter × Hunter, Apothecary Diaries,
Haikyuu, The World's Strongest Witch, Your Name, One Piece and Detective Conan.
This establishes sample coverage, not a complete catalogue guarantee.

The response contains the Anime-Sama slug, seasons, source episode indexes and
known player URLs; unresolved players may require the public
`/anime/episode/{slug}?season={path}&episode={index}` endpoint. Jujutsu S1E1 and
Witch S1E8 both passed that endpoint, in 0.29s and 1.44s respectively. These are
embed-player addresses, not universally resolved playable media. The published
`resolve=1` extraction branch requires VIP access; existing host resolvers remain
necessary for the ordinary public route.

Repeated title requests with a browser User-Agent took 0.14–0.41s in nine samples;
initial samples ranged up to 0.96s. Requests using Python's default User-Agent
returned 403; that is a header control, not evidence of an API outage. Timing uses
cloud Python HTTP and is not a phone/TV latency guarantee.

## Controlled discovery prototype

An ignored temporary copy of the generated native bundle inserted a single lookup
only after the ordinary direct-slug attempt failed. It required one unambiguous
valid slug, fetched that page directly from the configured Anime-Sama origin and
retained existing typed-ID/title/year acceptance. Empty, invalid or failed hints
fell through to the original search. The API's seasons/player arrays were not
used. Episode mapping, selected editions and resolvers were unchanged.

The real Mobile wrapper ran the current selection routine and the temporary copy,
two fresh invocations per case, without resolving video hosts. Representative
medians (seconds) and requests per invocation:

| Case | Current discovery | Hint prototype | Requests, current → prototype |
| --- | --- | --- | --- |
| Witch S1E8 | 2.16 | 1.34 | 8 → 8 |
| Haikyuu S2E15 | 2.17 | 1.18 | 7 → 6 |
| Jujutsu S1E1 | Direct path succeeds | Same path; no hint request | 4 → 4 |
| Hunter S1E1 | Direct path succeeds | Same path; no hint request | 4 → 4 |

The successful current/prototype selections have identical source paths, episode
slots and edition choices in these four cases. Different timings on an unchanged
path are network variation, not an optimization benefit. The measurements are
exploratory, with two non-interleaved samples, not a production speed benchmark.

A separate local-slug control removed apostrophes before constructing Witch's
candidate path. It selected the same slot without Movix, in six requests rather
than eight (1.68s and2.03s). This shows the API is not necessary to fix that
specific spelling mismatch. Those non-interleaved timings do not establish that
one alternative is intrinsically faster. Fix cheap deterministic slug handling
before attributing every saved search to a need for an external API; the Haikyuu
and Apothecary cases illustrate broader ID-lookup value.

Apothecary Diaries native S3E9 returned `NO_EXACT_SOURCE_ALIAS` in both current
selection attempts. The hint prototype instead verified the source page and
selected VOSTFR slot8 in both attempts. This is title-discovery evidence only:
no private Xperience/AIOmetadata configuration or playback was validated in that
prototype. It is not a general claim that all Apothecary profiles are broken.

Unmodified full native ANSEmbed controls took 3.67s/12 requests for Jujutsu S1E1
(two streams) and 3.37s/12 requests for Witch S1E8 (one stream). Source-link exchange,
host extraction and media validation remain after discovery. The discovery saving
cannot be applied as a fixed percentage to total loading time or video startup.

## Why not replace the pipeline with this API?

- It maps the **series/movie identity**, not an arbitrary TVDB/Kitsu episode to
  Anime-Sama. Hunter's API entry still has its 148-episode 2011 group alongside
  the 1999 and Kai groups. Our episode/edition selection remains necessary.
- Published code uses the source's typed TMDB links, with ARM as a guarded aid
  where links are absent. It can return no match, including index/database
  failures; an empty result must not disable the direct source route.
- The published route returns cached inventories and starts background refresh.
  It has a one-hour title-check interval and a first-scan wait bounded at12s.
  Same-day releases and uncached titles need a direct-source fallback. No actual
  stale-episode failure was demonstrated in this investigation.
- Full inventories are returned even for a slug lookup. One Piece was629,698
  bytes/1,374 entries; Conan265,667 bytes/1,250 entries. Do not make every already
  successful direct lookup download these arrays just to learn the source slug.
- The API filters players using its own dead-player list. Replacing our complete
  source inventories could therefore change candidate coverage. Do not silently
  adopt its filtering or a different season's numbering.
- A third-party API outage or slow scan should not penalize the healthy path.
  Phone plugin entries are independent, so unconditional calls could repeat six
  times. The hosted addon already has bounded shared HTTP caching, making its
  warm-request savings different from cold phone-plugin requests.
  A new API origin would need an explicit cache-policy review; it is not
  automatically covered by existing host-cache rules.

A future implementation should cache only a verified typed-ID → source-path hint,
retain existing conflict/ambiguity guards and search fallback, and test native/+
tracks, custom source origins, TV/Mobile, empty/error responses and release-day
missing episodes before publication. Keep the broader cached-episode/player
shortcut as separate work rather than assuming it is equivalent to a title hint.

Count correction: the earlier comparison of Witch's8 API entries against12
metadata episodes was invalid. A direct source-page parse confirmed8 published
slots, matching the API. Apothecary S3 and Jujutsu S1 likewise had9 and24 source
slots. Planned metadata episodes are not proof of published source availability.

This is an explicitly requested one-off repository/API investigation. No Movix
public-repository monitoring was added to maintenance.
