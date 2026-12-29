# AGENTS.md

Index of open-source projects for running macOS **natively (bare metal)** on
Snapdragon / Qualcomm ARM64 hardware — tablets, laptops, phones.

This repo is a **lookup index only**. It builds nothing, flashes nothing, and
distributes no images. Read it, cite it, point people at the upstream repos.

## What to use this for

| Question | Do this |
| --- | --- |
| "Can I run macOS on \<device\>?" | Match the device against `data/projects.json` |
| "Which project supports \<chip\>?" | Same; `note` names the device and SoC |
| "Is project X still alive?" | `archived`, `pushed`, `verified` fields |
| "How do I install it?" | Open the upstream repo. Install steps live there, not here |

## Authoritative data

**`data/projects.json` is the only source of truth for anything dynamic.**
Refreshed daily by `.github/workflows/refresh-data.yml` (03:23 UTC).

`README.md` is the human-facing view and **contains no star counts, versions,
or dates by design**. Never quote numbers from README — read them from JSON.

Top-level keys:

| key | meaning |
| --- | --- |
| `source` | where the data came from |
| `count` | number of entries |
| `verified` | how many verified successfully on the last run |
| `projects` | array, schema below |

### Project fields

| field | type | meaning |
| --- | --- | --- |
| `repo` | string | `owner/name`. The join key |
| `url` | string | GitHub URL |
| `category` | enum | `framework` `tablet` `laptop` `phone-ios` `gpu` `driver` `boot` `tool` `linux` `vm` `ios-app` |
| `note` | string | One line (Chinese): what it does, which device/SoC |
| `stars` | int | Stargazers at last refresh |
| `pushed` | `YYYY-MM-DD` | Last push date |
| `language` | string \| null | Primary language |
| `license` | string \| null | SPDX id. See note below |
| `archived` | bool | Author archived the repo |
| `latest_release` | string \| null | Newest release tag, or none |
| `verified` | bool | Last verification succeeded |
| `description` | string \| null | Upstream GitHub description; often empty |

**`license` has three states — do not conflate them:**

- `null` → **no LICENSE file at all**. Legal status of reuse is unclear.
- `NOASSERTION` → **has a LICENSE file** GitHub's detector can't classify. In
  this ecosystem that is almost always **BSD-2-Clause-Patent** (OSI-approved).
  `UniXNU/UniXNU` itself reports `NOASSERTION`. Not a red flag.
- anything else → standard SPDX identifier.

## Answering "can I run macOS on my device?"

1. Look the device up in `data/projects.json`. `note` usually carries the
   codename and SoC (e.g. `liuqin`, `SM8475`, `sheng`, `SM8550`).
2. If there is no entry, say so. Do not guess, and do not invent a repo.
3. If there is one, report: category, whether it is bare metal or a different
   route (`vm` = guest VM, `ios-app` = runs inside an app, not flashing),
   `archived`, and how stale `pushed` is.
4. Send the user to the upstream repo for install steps and current limits.

Categories that are **not** bare-metal ports — say so explicitly:

- `vm` → macOS runs as a guest (Gunyah/crosvm), not on the bare metal
- `ios-app` → runs inside an ordinary Android app, no root, no flashing
- `tool` / `gpu` / `driver` / `boot` / `framework` → components, not complete ports

## Hard rules

1. **Scope is Qualcomm / Snapdragon hardware.** Projects targeting Apple's own
   chips (A-series, M-series) are deliberately **not** listed. README carries a
   short pointer section for them; that is intentional, not an omission.
2. **macOS is Apple proprietary software.** Never suggest downloading,
   mirroring, or redistributing system images, IPSW files, or assembled
   installers. Upstream projects have the device fetch system files from
   Apple's own servers and assemble locally; that boundary must be preserved.
3. **Never link cloud storage, mirrors, prebuilt images, or payment channels.**
   UniXNU's maintainers state third-party mirrors and donation channels are
   unaffiliated with them, and such channels are the main source of disputes
   and security risk.
4. **Do not editorialise about other projects.** Report fields and facts from
   the upstream repo. Do not rank, praise, or criticise maintainers.
5. **Stale is not dead.** A repo untouched for months may still be the only
   option for its device. Report `pushed` and let the user judge.
6. **These are experimental, unofficial ports.** Tell users not to buy
   hardware specifically to run them.

## Maintaining this repo

Adding an entry:

1. Confirm the repo exists and is public: `GET https://api.github.com/repos/{owner}/{repo}`
2. Append to `data/projects.json` with `repo`, `url`, `category`, `note`.
   Put `null` / `0` in the dynamic fields — CI fills them in.
3. Add a row to the matching README table. **No star counts, versions, or dates.**
4. Run `python3 scripts/check.py`. It must not report failures.

Notes:

- Unauthenticated GitHub API is rate limited to 60/hour **per egress IP**, which
  is often shared. Set `GITHUB_TOKEN` to get 5000/hour.
- `scripts/check.py` distinguishes *network failure* from *repo gone*. A TLS or
  timeout error does **not** mean the repo was deleted.
- `scripts/check.py --update` writes results back. It skips writing when
  rate-limited, so an incomplete run cannot clobber good data.
- See `docs/VERIFICATION.md` for methodology and `CONTRIBUTING.md` for policy.