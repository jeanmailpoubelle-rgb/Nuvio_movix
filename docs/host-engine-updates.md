# Hosted engine releases

Sources Host0.3.2/API2 separates Android runtime updates from discovery/mapping/
resolver updates. Phone plugins and hosted engines consume the same generated
production bundles. `scripts/build.cjs` maintains `hosted-engines/bundled.json`;
never hand-edit hashes or resolver assets.

## Trust and delivery

The APK pins `hosted-engines/release-public.pem`. Its corresponding RSA3072
private key is outside the repository. Signed channel metadata lives at
`hosted-engines/stable.json`; its payload includes a monotonic sequence, exact
40-character tested source revision, API/minimum-app requirements, independent
family versions, entries/types and immutable GitHub bundle URLs with SHA256.
The signature authenticates the exact decoded payload bytes, not reserialized JSON.

An update downloads all required files into private staging storage, verifies
bounds/hashes, loads every unique bundle in QuickJS without network capabilities,
checks `getStreams`, renames the complete directory and atomically replaces its
state pointer. No clients can specify executable URLs. Source/player pages do not
become executable downloaded code. No playlist decoding, token stripping or media
proxy is introduced.

Checks are single-flight, nonblocking for lookup, startup/on-use with a six-hour
persisted cooldown, and manual on demand. No idle timer/wake lock. One lookup
captures one package. Generation+file+entry keys prevent stale bytecode reuse.
A shared transport/cache is retained; sessions stay inside individual JS lookups.

Startup authenticates installed metadata and rehashes code before use. A damaged
current package falls back to a verified previous package or the APK. Interrupted
staging/state writes are never activated. Failed checks retain current code.
**Use previous verified engines** explicitly rolls back, preserves all addon URLs,
and blocks reinstallation of that release until a higher sequence appears.
Empty/missing/contradictory metadata and source outages never trigger rollback.

## CI publishing

`.github/workflows/host-engine-release.yml` follows a successful Android host
workflow on main. It tests maintained plugin distributions and Python runtime
fixtures, reruns host ABI/authentication tests and signs only that checked commit.
Publishing verifies that main still has the tested catalogue/key; documentation or
mapping-data-only advancement is allowed. Stale jobs never overwrite newer engine code.
Only the authenticated channel metadata is committed. Bundle URLs point to the
immutable tested commit, so a later push cannot mutate an installed release.
Unchanged family versions/hashes do not create redundant releases.

One-time repository secret: **HOST_ENGINE_SIGNING_KEY**, containing the PEM private
key corresponding to the public key already pinned in this APK. Do not paste it
into chat, source, release assets, job logs or public issues. The task's GitHub
connection cannot create Actions secrets (HTTP403). Until an administrator saves
that secret, publishing can be done locally with the retained private release key;
the Android updater is functional, but CI cannot sign future releases unaided.
The retained private workspace copy is
`/workspace/shared/host-engine-signing/release.pem`; retrieve it privately for
enrollment/backup, not through public GitHub assets. Do not generate a different
key without coordinating a new trusted APK.

For a tested local release:

```sh
python scripts/publish_host_engines.py \
  --revision FULL_TESTED_COMMIT_SHA \
  --sequence MONOTONIC_RELEASE_NUMBER \
  --key /private/path/release.pem
```

Commit/push only `hosted-engines/stable.json`. The first manually published
sequence should be below the next GitHub workflow run ID. The helper verifies its
own signature against the pinned public key before writing channel metadata.
For CI secret enrollment from a trusted local machine with admin credentials:

```sh
gh secret set HOST_ENGINE_SIGNING_KEY --repo jeanmailpoubelle-rgb/Nuvio_movix < /private/path/release.pem
```

This uses a distinct key from the APK certificate and ngrok SSH identity. APK
updates retain package identity and original certificate. A runtime API mismatch
or higher minimum-app release requires updating the APK; it is never forced into
an incompatible runtime. Phone-only plugins continue their Nuvio refresh path.

## Maintenance acceptance

Check channel signature, immutable-file hashes, active family versions, compatible
API/app requirements and the source revision's completed tests. Exercise bad
signature, changed code, unsupported host, missing export, offline GitHub,
concurrent check/lookup, interrupted writes, startup corruption, previous-release
rollback and a later update. Also retain transport/media, per-entry dispatch,
missing-mapping and no-idle-work tests. Mobile addon subtitle headers are a known client limitation; preserve inline TV
tracks and explicit media types, and test the fresh selected-entry subtitle resource, including cross-preset and post-edit isolation.
Core regression coverage lives in
`HostedEnginesTest`; the normal plugin suites remain mandatory.

Physical Pixel hot-update lookup continuity, OEM reboot handling and cross-network
media playback are separate device acceptance; JVM/emulator success cannot prove
those conditions.

The existing daily AniBridge producer remains separate: data pointers/shards are
refreshed by `sources-en-mappings.yml` and consumed by engines as before. An engine
release changes executable discovery/mapping/resolver logic; it does not replace
the daily data workflow or cache signed media.

## POST runtime boundary (0.3.1)

Host0.3.1/code10 implements runtime API2: bounded64KiB UTF-8 POST bodies,
four-argument TV and six-argument Mobile/text bridge compatibility. GET/HEAD
and metadata-cache behaviour stay intact; POST/media grants are never cached.
New bundles declare API2/minApp10. Host0.3.0 refuses these updates and retains its
working package; install the new APK first. The new runtime accepts API1 releases
for verified rollback. A JavaScript-only update cannot add the missing native POST
contract to an older APK.

## 29 November 2026 — engine 11

Authenticated sequence11 delivers Anime-Sama+1.3.0-beta.29's narrowly verified
Xperience early-release mapping. It uses the existing API2/minApp10 contract and
retained release key; compatible Sources Host installs need an engine refresh,
not a new APK. FR/EN versions and policies are unchanged. Normal startup/on-use
checks retain their six-hour cooldown; use the manual engine check for immediate
installation. See [public evidence](../tests/evidence/overgeared-xperience-2026-11-29.json).

## 29 November2026 — engine12 and Host0.3.2

Authenticated sequence12 contains FR+beta33, Anime-Sama+beta30 and EN+beta23.
It updates Frembed to `.rest`, adds optional scoped source-domain settings and
recognizes the verified doodstream.com alias. It retains API2/minApp10 and the
existing release key, so Host0.3.1 can receive engine fixes without reinstalling.
Host0.3.2/code11 adds the source-domain editor and reset UI; those Android controls
require the new APK. Both use the [same schema and reset contract](source-domains.md).
The signing certificate remains the original certificate; no keys/manifests are in
engine metadata or APKs.

## 10 December2026 — engine14

Authenticated engine14 packages FR+beta35's Yablom markup repair and Zagziv
backup shortcut from tested source `9b853b4`. API2/minApp10 and the pinned
release key remain unchanged. Signature and all9 immutable remote files verify;
Host0.3.2 can receive the fix through its engine update check without another
APK. Native phone plugins use FR1.8.35; mapped phone entries use FR+beta35.

## 12 December2026 — engine15

Authenticated engine15 changes Anime-Sama+'s maintained source origin to `.tv`,
from tested source `c9afe52`. API2/minApp10 and the pinned key remain unchanged;
all9 immutable file hashes verify. No new APK. This update cannot solve an
upstream Cloudflare challenge; see the [scoped findings](investigations/anime-sama-tv-2026-12-12.md).

## 17 December2026 — engine16

Authenticated engine16 packages FR+beta36's Frembed `.cv` default from tested
source `c98d36c`. API2/minApp10 and the pinned key remain unchanged; signature
and all9 immutable remote file hashes verify. Host0.3.2 can receive this repair
through its engine check without another APK. Source overrides remain explicit;
an old manually saved address must be edited or ignored with domain defaults.

## 21 December 2026 — engine 17

Authenticated engine 17 is live on `main` (release commit `8950759`, changing
only `hosted-engines/stable.json`), packaging Sources FR+ `1.9.0-beta.37`'s
removal of failing `purestream.cc` from tested source revision `8ee5a97`
(PR #15; Anime-Sama+ `1.3.0-beta.31`, Sources EN+ `0.1.0-beta.23`).
`api: 2`, `minApp: 10`, and the pinned release key remain unchanged; no new APK
is required.

The published manifest verifies cleanly against `hosted-engines/release-public.pem`
(RSA-SHA256 `Verified OK`), and all 9/9 immutable remote file SHA-256 hashes
match. GitHub returned HTTP `403` on the Actions secrets public-key endpoint,
so `HOST_ENGINE_SIGNING_KEY` was not enrolled and signing completed locally.

Users can tap **Check for engine updates** in Sources Host to check for and
download engine 17 without waiting for the automatic check. Automatic checks
run at startup or on use after the six-hour cooldown, so waiting alone won't
trigger an update.
