# Ani.pm Beta unavailable — 18 December 2026

Beta is currently unavailable upstream. No production playback change was made.

Fresh public requests to `/api/anime/beta-server/{anilistId}` on both `ani.pm`
and `anipm.pk` returned HTTP 200 with `available: false` and `off: true` for
Hunter × Hunter (11061), Apothecary Diaries S2 (176301), Apothecary Diaries S3
(195516), and Jujutsu Kaisen S1 (113415). HTTP 200 is a successful status lookup,
not evidence that a playable Beta stream exists. The user also confirmed Beta
does not play on the website. This points to upstream availability rather than
the plugin's metadata adapter, episode mapping, or old lookup domain.

The current website exposes an `anipmPackages` inventory and the public
`/api/anime/anipm-server/_packages?anilistId=176301` endpoint. The inspected
episode inventory advertises edition flags but supplies no explicit master URL
for the tested episode. It is not a verified replacement for Beta or proof of
multi-audio availability. Static inspection of the deployed parent/player assets
did not establish a working replacement route. Do not invent media paths from
package keys or strip expiry/capability data to bypass the unavailable grant.

Standard and Beta remain independent plugin entries. Leave Beta enabled if
desired: it returns no streams while upstream reports unavailable. No APK or
engine update can restore a server switched off by the provider. Recheck both
domains' availability responses and fresh grants when the website's Beta player
recovers; then verify master, preferred audio, and media before changing routes.

Only public status/schema facts are recorded here. Raw player documents,
session grants, signed media URLs, and private configuration are not retained
in this report. Physical playback was not tested from the development machine.
