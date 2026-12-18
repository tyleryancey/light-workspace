# Tool Library vetting & the defense doc

The public Tool Library is reviewed by hand before a tool can be installed by
anyone. The job here is to make the reviewer's answer obviously "yes" — and to
have already written down *why* for anything that isn't obvious. Do this
thinking at idea time, not at submission time; a category problem discovered
after the tool is built is expensive, and one discovered by the reviewer is worse.

## Category risk — name it on day one

When a new tool idea appears, state its category and how close it sits to a
banned one. The categories that draw scrutiny:

- **Browser-adjacent.** Any `WebView`, embedded browser, or "render arbitrary
  remote HTML" surface. This is the sharpest line the LP3 draws. Native Compose
  only.
- **Feed-adjacent / infinite.** Endless scroll, a timeline, a "what's new"
  stream, anything designed to be checked compulsively. LP3 tools are **finite by
  rule** — the content has an end (a week of data, a fixed-size archive, a bounded
  loop).
- **Messaging / social.** Chat, presence, "who's online", notifications that
  nudge. If two humans communicate through the tool, the surface must stay as
  small as a postcard: moves/values only, no free text, no presence, no
  timestamps-since-seen.
- **Commercial.** Paid accounts, ads, upsell, purchase flows, anything monetized.
  Tools are non-commercial and open-source.
- **Network content in general.** Even a benign fetch (weather, tides, a game
  relay) invites the question "is this a content feed?" — answer it preemptively:
  one source, one purpose, a finite render, a clear cadence.

If an idea lands in or near any of these, it needs a **defense one-pager** kept
current through the whole build. If it's clearly clear (offline, no permissions,
finite), a one-line note in the handoff doc that you considered category and it's
clean is enough.

## The defense one-pager

Write it *for the reviewer*: short, plain, and specific to this tool. It states
the category, then knocks down each nearby banned category with a concrete
reason grounded in how the tool actually works. It lives as a **"Why this is a
clean tool to vet"** section in `tool/README.md` for a submission-ready tool, and
as a standalone note earlier. Update it whenever the design changes — a new
permission, a new network call, a new screen can all move the category line.

**Template:**

```markdown
## Why this is a clean tool to vet

<One sentence: what the tool is and its category — "a finite offline game",
"a once-a-day public-data reader".>

- **Not a feed / not infinite:** <the concrete bound — "seven days then nothing
  to scroll", "archive capped at N", "one ~14s loop">.
- **Not browser-adjacent:** native Compose (+ Canvas); no WebView, no remote HTML.
- **Not messaging/social:** <none, or the postcard-sized surface — "moves only,
  no chat, no presence">.
- **Not commercial:** open-source, no accounts, no ads, no telemetry.
- **Permissions:** `<the list, ideally []>` — <why each is needed, or why none is>.
- **Dependencies:** allow-listed only <or: the allow-list PR that adds X, linked>.
- **Data:** <what leaves the device, to where, how often — or "nothing; offline">.
```

**Model defenses from shipped tools** (match this register — factual, finite,
unembellished):

- *Ringtone Studio:* "a finite creative tool: a composition runs ~13–14 seconds,
  the saved list is capped, and the output is consumed by the OS itself via the
  SDK's own SetRingtone method… No network permission, no accounts, no feed."
- *Tides:* "fetches a seven-day table of public-domain NOAA predictions for one
  user-chosen station, once a day, and renders it as a finite list. No account,
  no key, no feed, no infinite anything — the screen ends where the week ends."
- *Chess:* "a complete game that works with the radios off… no network, no
  permissions, no feed — a shelf-mate to Sudoku," with the multiplayer update
  framed as "the surface area of a postcard: two humans, moves only, no chat, no
  presence."

## Submission checklist

- **`permissions = []`** if at all possible — an empty list reads best in review.
  Each permission you do request needs a one-line justification in the defense doc.
- **Native Compose throughout** — no WebView anywhere in the tool.
- **Only allow-listed dependencies** (`references/sdk-facts.md` §6). Any addition
  is a merged PR to the allow-list, linked in the defense doc — never a shim.
- **`tool/README.md`** carries the real documentation: what it does, screenshots,
  and the "Why this is a clean tool to vet" section. (Root `README.md`/`LICENSE`
  stay the generic upstream template — that's the sibling-tool convention.)
- **License** inherits the repo's root `LICENSE` (MIT, matching the portfolio)
  unless there's a reason otherwise — state it explicitly in the README.
- **Category defense current** — the one-pager reflects the tool as it actually
  ships, with no open question a reviewer would raise first.
- **The finite-by-rule check** — confirm there's no infinite surface: every list
  is bounded, every loop terminates, nothing is designed to be checked compulsively.
