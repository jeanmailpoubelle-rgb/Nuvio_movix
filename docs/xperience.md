# Xperience input metadata — +

Current playback versions: Sources FR+ **1.9.0-beta.32**, Anime-Sama+ **1.3.0-beta.29**,
Sources EN+ **0.1.0-beta.22**.
Native and + products share main; the native metadata contract is retained. This adapter preserves the existing AIOmetadata path;
settings default to AIOmetadata for existing installations.

## Profile and entry setup

In Xperience, start with TMDB regular series, TVDB anime metadata and IMDb anime
stream IDs. Seasonal numbering is the clearest presentation for this test; the
private profile check confirms seasonal episode fields for the sampled anime,
without establishing what changing the numbering option does to every response.

Refresh the Preview plugin repositories. In **each enabled entry’s gear**:

1. Keep configured episode metadata enabled (FR/Anime-Sama: the option labelled
   **Ma configuration AIOmetadata / Xperience**, not native).
2. Select **Xperience** under **Manifeste actif**.
3. Paste your private URL into **Manifeste personnel Xperience**. You can also
   save an AIOmetadata URL in its separate field. Enter both once; switching
   **Manifeste actif** afterward keeps both URLs.
4. Use **IMDb** query format. For FR/Anime-Sama select **Automatique —
   correspondance vérifiée, profils mixtes** to handle TVDB anime and TMDB regular
   series without guessing the provider. For EN select **TVDB — Aired Order** for
   this TVDB anime profile. Save. Explicit TVDB/TMDB choices remain available for
   a single known order. EN does not offer automatic order.
5. Configure diagnostic and EN Standard/Beta entries separately when used. On the
   episode diagnostic, also leave its expected list at TVDB for this anime test.

These choices are per entry/device. Switching Nuvio profiles does not
necessarily switch a plugin’s saved manifest/order. Never paste your private URL
into GitHub issues, source code or reports. Actions secrets configure cloud tests,
not the phone. TV1.0.0 still lacks the private-settings editor.

## Untouched order selector fix

The reported Hunter S1E1 failure returned `INPUT_METADATA_PROVIDER_REQUIRED`
before discovery: an untouched order selector was absent at runtime even though
the gear showed a default. Preview now applies the displayed defaults at runtime
as well. Refreshing the plugin is sufficient for this failure; do not repaste
working saved manifests. Invalid explicit choices still reject. Configured live run44935071888 confirms
Hunter S1E1 returns FR main, Anime-Sama ANSEmbed, EN Standard and Beta links with
only the active manifest queried. See [evidence](../tests/evidence/xperience-hunter-defaults-2026-11-21.json).

## Saving and switching both manifests

Both URL fields are password-style private settings. The active selector chooses
one; the inactive URL is never queried. An empty/invalid active slot returns no
links instead of falling back to the other addon. Existing single-field settings
remain usable until dedicated slots are saved. To use two-slot switching, enter
both URLs once in the new fields. Clearing a slot does not revive the legacy URL.
This remains per entry/device, not a profile-wide automatic switch. Query format
and episode-order choices remain separate settings; the TVDB/IMDb anime setup
can keep those choices when switching between the two manifests.

## What is different from AIOmetadata

The tested Xperience responses expose IMDb identity and seasonal video rows but
omit AIOmetadata’s `_metaProvider`, `_tvdbId` and `_tmdbId` stamps. Silently treating
them as AIOmetadata leaves the provider unknown. The explicit Xperience adapter
validates series/stream identity. FR/Anime-Sama automatic mode leaves an absent
provider unknown and uses external-ID or unique-title/release correspondence; it
does not guess the provider. Without external IDs or matching titles it may use
an exact IMDb stream ID plus a release unique in both independently identified
series inventories. Repeated batch dates, duplicate IDs and conflicting dates
remain rejected. Explicit modes use the user’s declared order and
reject an available conflicting provider stamp.

For explicitly declared TVDB input, the selected episode must have one unique extractable TVDB
episode ID, using an explicit supported field or a trusted TVDB artwork URL.
Duplicate IDs stop the lookup. Sources EN beta.22 can recover a missing ID
through an independently identified Cinemeta episode with an exact unique IMDb
stream ID and a unique compatible release in both inventories; FR/Anime-Sama
explicit-mode requirements remain unchanged. There is no source-length or same-numbered
season guess. This conservative restriction is specific to Xperience; the
existing AIOmetadata fallback for opaque artwork is unchanged. An opaque/custom
image service may therefore prevent Xperience translation until independently
verifiable episode identity is added. Automatic FR/Anime-Sama mode can instead
use an existing unique-title/release proof; duplicate known episode IDs still
reject. No match means no guessed result.

FR/Anime-Sama then use their existing external-ID/title/release/reference mapping.
Xperience TMDB mode requires unique episode evidence rather than the AIO
provider-coordinate shortcut. EN retains AniBridge’s directional ranges and
ani.zip’s veto-only policy: absent ani.zip data still does not invalidate a map.
Known contradictory facts still stop lookup. Resolvers, original signed masters,
language filtering and stream ordering are unchanged. Adapter selection and ordinary successful proofs add no request. If a date-only
reference and a next-day broadcast timestamp differ by25hours, a guarded fallback
may add one official TMDB episode read with translations. It requires exact
stream identity, unique source/target releases and unique titles matching that
official episode; only this independent proof permits the bounded broadcast-date
difference. For this official proof, release/title uniqueness is checked among regular
episodes; specials sharing an air date are not duplicate regular episodes.
Stream IDs must still be unique across the entire response. Duplicate regular
episodes or batch dates remain rejected. The global24-hour guard is unchanged. The injected TMDB key is
required; the fallback is cached only within the lookup.

## TVDB artwork formats

For Sources FR+ only, a regular TMDB episode with a generic name/batch release
can use a separate official-still proof after ordinary matching fails. Its image
must be unique in both selected and reference inventories, use the exact trusted
TMDB image origin, and match `still_path` from the official TMDB episode endpoint.
Series identity, unique stream/coordinate rows, unchanged same coordinates,
official translated names and bounded release times must also agree. This does
not treat an IMDb/TMDB suffix or a date alone as evidence. It never fetches an
image, guesses an offset or changes Anime-Sama/EN matching. Missing/reused images
or known TVDB episode identities remain unsupported by this fallback.

Vodix uses this proof with both Xperience and AIOmetadata after its existing
official-title proof fails. This covers generic batch drops such as The Remarried
Empress S1E1 without globally treating all Xperience episodes as TMDB.

For FR backends using Cinemeta order, the verified TMDB record must additionally
expose an explicit TVDB episode ID matching exactly one Cinemeta row with a
compatible release. That backend receives its own proven coordinates. Missing
or contradictory external IDs remain unavailable; the TMDB coordinate proof
does not imply Cinemeta uses the same season layout.

Preview recognizes exact trusted TVDB episode image paths in v4, older
`/banners/episodes/{show}/{episode}.jpg` and
`/banners/series/{show}/episodes/{episode}.jpg` forms. Vinland S1 used the third
form and was previously missing its episode ID; S2 used v4 and worked. The repair
extracts the ID locally and keeps independent identity/date checks. See
[the diagnosis](investigations/vinland-tvdb-artwork-2026-11-21.md).

## Evidence and maintenance

The first configured probe successfully read both IMDb and TMDB routes. Thirteen
selected anime episodes had the same TVDB episode identities as the configured
AIOmetadata control, including Hunter S2E1/S2E72 and the S2E62/E63 boundary,
Apothecary S1E1/S2E1/S3E1 and Haikyuu S2E15. Their dates are not byte-identical;
existing release/identity guards remain important. The regular Office control
has different season inventories between the two profiles and no extractable
TVDB IDs in the selected rows; do not label an entire Xperience profile TVDB
based only on anime success.

Final configured run44931860719 passes12/12 anime translation checks,3/3
diagnostics,6/6 mixed-profile controls and3/3 EN Standard/Beta source probes.
These are scoped HTTP/runtime checks, not physical playback confirmation.
[Final evidence](../tests/evidence/xperience-preview-acceptance-2026-11-21.json).

[Investigation](investigations/xperience-compatibility-2026-11-21.md) records the
public schema and configured probe. [Verification](../VERIFICATION.md) records
installed-entry live results when available. A metadata success alone is not
physical playback or complete catalogue coverage.

Repair settings/schema normalization in `src/input-metadata.js`, then test the
shared caller paths and EN independently. Missing Xperience TVDB episode evidence
reports `INPUT_METADATA_XPERIENCE_EPISODE_ID_REQUIRED`; an invalid saved order
reports `INPUT_METADATA_PROVIDER_REQUIRED`. Omitted/blank untouched selectors
use the same runtime defaults as the gear: verified automatic matching for
FR/Anime-Sama and TVDB Aired for EN. Explicit saved choices are preserved. Preserve all AIO/native regressions.
The `Xperience private metadata probe` workflow uses
`NUVIO_XPERIENCE_MANIFEST_URL`, compares sanitized metadata and exercises focused
FR/Anime-Sama translation plus independent EN Standard/Beta media. Manual runs
can select `facts_only=true` to inspect metadata without running playback checks.
The public-fact sample includes Jujutsu Kaisen S1E1–3 and S2E1 for comparing
season-specific identity failures. Its reports
must never contain private endpoints, raw metadata, signed streams or captions.

## Availability incident — 24 November2026

The configured Xperience manifest and all ten metadata requests (Hunter,
Apothecary, Haikyuu, Office and Vinland, each through IMDb and TMDB namespaces)
returned HTTP503 in the private cloud probe. FR/Anime-Sama translation checks
and EN installed entries stopped at the selected metadata request, before any
mapping or source lookup. The same probe's AIOmetadata control returned valid
series/episode data. The user restored links by selecting AIOmetadata on a host.
This is upstream metadata availability evidence, not a demonstrated wrong mapping.

Independent EN source controls returned streams and passed bounded media/caption
checks for Hunter Standard/Beta and Apothecary Standard/Beta. Direct Anime-Sama
Apothecary S2E1 source references returned two ANSEmbed links; one media sample
passed and one returned403, so source extraction is available but this does not
establish every CDN rendition is playable. No plugin update or automatic manifest
failover was made. Temporarily select the saved AIOmetadata manifest per host
only where its episode order matches the displayed profile; otherwise also use
the matching catalogue profile. Retry Xperience when its metadata API recovers.
See [sanitized evidence](../tests/evidence/xperience-outage-2026-11-24.json).

## Jujutsu Kaisen season1 — 25 November2026

Configured IMDb and TMDB queries both return S1E1–3 without explicit TVDB episode
IDs or an extractable TVDB artwork ID. S2E1 supplies episode9000784 through its
v4 thumbnail. The production selector with explicit Xperience TVDB order rejects
the three S1 rows as `INPUT_METADATA_XPERIENCE_EPISODE_ID_REQUIRED`; S2E1 passes.
This differs from the prior HTTP503 incident: metadata is readable, but lacks the
identity evidence required by this adapter. AIOmetadata's same S1 rows also lack
artwork episode IDs, but its explicit TVDB provider stamp follows the existing
supported path. The user confirms selecting AIOmetadata restores the EN links.

AniBridge contains the TVDB season1 → AniList113415 episodes1–24 correspondence.
With controlled input metadata, live S1E1–3 Standard and Beta discovery returns
SUB/DUB/MULTI, and bounded media/caption/preferred Beta audio checks pass. These
controls bypass the missing Xperience evidence; they are not configured-Xperience
acceptance for that initial investigation. EN beta.22 now supplies the guarded
Cinemeta identity fallback described in the [EN runbook](sources-en.md#xperience-missing-episode-id-fallback--beta22).
The exact episode ID plus unique IMDb/release proof is required; accepting
coordinates, counts or an IMDb suffix alone remains insufficient.
Do not repurpose ani.zip as a primary mapping source contrary to EN's veto-only
policy. The metadata probe now retains this cross-season sample and has a manual
facts-only mode. [Evidence](../tests/evidence/jjk-xperience-2026-11-25.json).

## Refresh code in each Nuvio profile

Nuvio Mobile stores downloaded plugin code and settings per profile. Refreshing
FR+ in the AIOmetadata profile does not establish that the Xperience profile is
using the same provider versions. On27 November the user confirmed older FR+
entries in the Xperience profile after updates worked in the AIOmetadata profile.
Switch to the affected profile, refresh the FR+ repository and verify every
relevant provider entry shows beta.29 or later. Preserve existing settings; no
reinstall or manifest replacement is needed. Device retest remains pending.

The configured Xperience search -> returned IMDb ID -> metadata probe agrees
with direct metadata for both reported titles. Current beta29's The Body
Coflix discovery returns3 links and Vodix1 with Xperience, matching native; the
focused probe does not include Frembed. This is not proof of phone playback or
all source availability. See [evidence](../tests/evidence/xperience-profile-cache-2026-11-27.json).

## Early streaming dates — 29 November 2026

Overgeared S1E1–2 exposed a five-day difference: Xperience reports the early
streaming date, while AIOmetadata and the reference use the broadcast date.
The known TVDB episode IDs agree. Anime-Sama+beta29 can recover these requests
with a second official ID check and unique translated episode titles; it never
widens the ordinary date window or guesses an episode offset. See the
[proof and rejection rules](anime-mapping-fallback.md#xperience-early-streaming-release-proof).
Refresh Anime-Sama+ in each Nuvio profile; per-entry settings are retained.
The live check verifies VF/VOSTFR source slots for E1/E2, not physical playback.
