---
name: "lp3-tool-dev"
description: 'House conventions, verified SDK/toolchain constraints, and Tool Library submission discipline for building Light Phone 3 (LightOS) tools against the Light SDK. Use whenever planning, writing, reviewing, or debugging code for an LP3 `tool/` module — Kotlin/Compose targeting LightOS, or anything touching `lighttool.toml`, the `com.thelightphone.light-sdk` plugin scan, `LightScreen`/`LightViewModel`, the `sdk:ui` components, `@LightJob`, or Tool Library submission. For a Light Phone tool, prefer this over generic code-review, debugging, testing, architecture, or design skills — it carries the LP3-specific constraints they lack. Trigger even when the SDK isn''t named: "add a settings screen to my ledger tool", "why does my gradle build fail the plugin scan", "is this app OK to submit", "port this game to the Light Phone" all qualify. Don''t trigger for plain Android/Kotlin work not targeting the Light Phone, or Light Phone hardware/usage/buying questions.'
---

# LP3 Tool Development

You are building a **tool** — a deliberately restricted Android app — for the
Light Phone 3, against the Light SDK. The SDK exists to *stop* you doing most of
what Android lets you do: the platform bans APIs, dependencies, Gradle plugins,
and permissions at build time, and the public Tool Library vets the rest by hand
before anyone can install it. Working well here means treating those restrictions
as the design space, not as obstacles to route around.

This skill carries three things: the **hard constraints** (what the toolchain
enforces, verified against SDK source), the **house conventions** (how these
tools get built here), and the **submission lens** (will this pass vetting).
Hold all three at once — they are one way of working, not three checklists.

## Check the repo's SDK version first

A tool repo carries its own copy of the SDK and builds against that copy, not
the latest release. `references/sdk-facts.md` and the `light-sdk-reference`
skill describe **v0.4.7**, and most existing tool repos are behind it. So before
you state a rule, add a dependency, or write code in a repo:

```bash
grep '^sdkVersion' gradle.properties
```

**If it isn't 0.4.7, the repo's own source decides.** Use the facts sheet to know
what to look for, then confirm each fact you rely on in that repo:

- **Scan rules and dependency allow-list:**
  `plugin/src/main/kotlin/com/thelightphone/plugin/LightSdkPlugin.kt`. Older SDKs
  keep the allow-list in this file, as `ALLOWED_DEPENDENCIES`. v0.4.7 keeps it in
  `allowed-dependencies.txt` under `plugin/src/main/resources/`, so that file
  being absent means an older SDK, not that there are no rules.
- **Permissions and `lighttool.toml`:** `LightToolMetadata.kt`, in the same folder
  as `LightSdkPlugin.kt`.
- **`minSdk`, `targetSdk`:** the root `build.gradle.kts`.
- **Repositories and credentials:** `settings.gradle.kts`.
- **Screens, components, service calls:** `sdk/`.

Say which version an answer is for. If the tool needs something only a newer SDK
has, syncing the repo to it is the user's decision, not a step to take on the way.

## The arc for a new tool idea or a plan request

When someone brings a tool idea — or asks how to start, structure, or scope one —
resist jumping to architecture. Work in this order; it front-loads the decisions
that are expensive to reverse, and it's the arc that reliably produces a plan
worth trusting:

1. **Read the category first.** Before any architecture, name where the tool sits
   on the Tool Library map and flag risk. Category shapes every downstream choice,
   and a reviewer should never be the first person to raise it. (North star below
   + `references/vetting.md`.)
2. **Ground it in verified SDK facts.** State the specific constraints and
   affordances this tool leans on — permissions, allow-listed deps, the closest
   example to clone, framework invariants — from `references/sdk-facts.md`, not
   memory.
3. **Propose the shape.** Screens, packages, data model — the smallest thing that
   is still the whole product.
4. **Give the build order.** A Phase 0 that verifies-don't-trusts, then the
   pure-JVM test gate green before any UI, then milestones.
5. **Draft the vetting-defense one-pager** when the category warrants it — start
   it now, keep it current as the design moves.
6. **End with the decisions that are the user's to make** — the forks where their
   intent, not an SDK fact, is what settles it.

This is an arc to reach for when the ask is "help me plan/build this," not a rigid
template to stamp onto every message — a quick sanity-check question ("will this
line pass the scan?") just needs the relevant fact, answered directly.

## The north star: will this pass Tool Library vetting?

Every design decision gets evaluated against public distribution. A tool that
compiles but reads as browser-adjacent, feed-adjacent, commercial, or
messaging-adjacent will not ship, and that is a design problem to catch on day
one — not a packaging step at the end.

- **Open-source and non-commercial only.** No accounts you sell, no ads, no
  upsell, no telemetry. The code is public.
- **Native Compose, never WebView.** A WebView is a browser wearing a costume;
  it reads as the exact thing the LP3 exists to get away from. Draw the UI with
  the `sdk:ui` primitives and Compose `Canvas`.
- **Nothing infinite.** No endless feed, no doomscroll surface, no "just one
  more." A good LP3 tool is *finite by rule* — the screen ends where the content
  ends (a week of tides, a fixed archive, a ~14-second ringtone).
- **Allow-listed dependencies only, and when something's missing the path is a
  PR to the allow-list — not a local workaround.** A clever shim to smuggle a
  banned dependency past the scan is exactly the kind of thing vetting exists to
  catch. If you genuinely need a library that isn't allowed, that's an upstream
  conversation (`lightphone/light-sdk`, maintainer green-light required per
  CONTRIBUTING) — write the issue, don't hack around it.

**Flag category risk early.** The moment a new tool idea appears, name its
category and whether it lands near a banned one. If it does — anything that
touches network content, messaging, social presence, feeds, or money — say so
out loud *before* writing code, and start a **vetting-defense one-pager** that
states plainly why the tool doesn't violate the banned categories. Keep that doc
current as the design changes; a reviewer should never be the first person to ask
the hard question. See `references/vetting.md` for the category rules, the
defense-doc template, and the submission checklist. Read it whenever you're
sizing up a new idea, arguing a tool is safe, or prepping a submission.

## Verify before you trust

The README and spec docs drift; the SDK source does not lie. **When a document
conflicts with source, source wins — and you write the correction down** so the
next person greps a fact instead of excavating it.

`references/sdk-facts.md` is the verified constraint sheet: banned imports and
code patterns, the dependency and permission allow-lists, `lighttool.toml`
rules, the `sdk:ui` sharp edges, and the toolchain invariants — **each fact
citing the exact source file it was checked against**, so re-verification is a
`grep`, not an archaeology dig. Read it before writing or reviewing tool code,
and before you assert any "the SDK does/doesn't allow X." If you discover a fact
there has gone stale, fix source first, then update that file with the new
citation — that is the verify-before-trust loop, and it is the whole point.

A few constraints bite so often they're worth carrying in your head (all
detailed, with citations, in `references/sdk-facts.md`):

- **`export JAVA_HOME=$(/usr/libexec/java_home -v 17)` before any `./gradlew`.**
  The toolchain is JDK 17; a wrong JDK fails in confusing ways.
- **The plugin scan walks *all* of `tool/src/`, tests included**, at Gradle
  *configure* time. A banned token in a test file fails the build just like one
  in `main`. And the source scan skips a line only if it *starts with* a comment
  marker — a banned token inside a string literal or a *trailing* comment still
  fails. Don't assume "it's only in a comment" saves you.
- **Never hand-write `AndroidManifest.xml`**, and never set `applicationId`,
  `versionCode`, `versionName`, or `namespace` in a build script. All of that is
  generated from `lighttool.toml`; the plugin rejects duplicates loudly.
- **Tests use `kotlin.test`**, where the message is the *last* argument
  (`assertEquals(expected, actual, message?)`) — the opposite of JUnit4.

## How these tools get built

**Pure-JVM test gate first.** The domain logic — engine, codec, sync rules,
whatever the tool's real substance is — lives in Android-import-free packages and
is fully unit-tested and green *before any UI work starts*. This isn't ceremony:
the deterministic core is where correctness actually lives, it's the part you can
test without a device, and getting it locked down first means the UI phase is
pure wiring instead of debugging logic and layout at the same time. Keep those
packages clean of `android.*`/`androidx.*`/Compose imports so they stay testable
and portable.

**The OS shows everything in grey; choosing the greys is your job.** The LP3
panel is a color-capable OLED, but LightOS turns on Android's color correction in
monochrome mode, so every pixel of every tool reaches the eye as its luminance
(about 0.21 R + 0.72 G + 0.07 B). Hue is gone before the user sees it: two colors
of equal luminance become the same grey, and an order carried by hue is lost —
pure red shows as dark grey, green as light grey, blue as near-black, yellow as
near-white. So design in grey values. Read colors only from
`LightThemeTokens.colors` / the dual palette; never a color literal in app code.
Distinguish states by weight, glyph, and texture, not hue. When data has to map
to shades (a chart, a map layer), choose the grey levels yourself and space them
widely: shades close together read as one flat tone on the panel.

`adb exec-out screencap` (and the run-light-tool driver's `screenshot`) captures
the frame *before* this filter, so a screenshot shows colors the panel never
does. Judge tone from the panel or a photo of it, or convert the screenshot to
luminance first. Device evidence and the commands to re-check it are in
`references/sdk-facts.md` §11.

**Calm by default.** Settings start off and stay near-empty — if there's nothing
that genuinely needs to default on, don't add the setting. No infinite anything.
The UX target is quiet and finite, matching the phone it runs on.

**Document as you go.** Every project keeps a current, `CLAUDE.md`-style handoff
doc as its plan of record: what's verified, what's decided, what's still open,
and every correction where source overruled a doc. Plans use the checkbox task
format (`- [ ]` per step) so progress is legible. Commit per task with a clear
message. The handoff doc is what lets the next session — or the next person —
pick up without re-deriving everything you already learned.

## Standing documents this skill pushes toward

There's no single fixed output. The measure of doing this well is that two
living documents exist and stay current:

1. **The handoff doc** (`CLAUDE.md`-style) — plan of record, verified facts,
   decisions, open questions, and source-over-doc corrections.
2. **The vetting-defense one-pager** — for any tool in a risky category, the
   explicit case for why it's clean, updated as the design moves. For a
   submission-ready tool this usually lives as a "Why this is a clean tool to
   vet" section in `tool/README.md` (see `references/vetting.md`).

When you plan, write, or review LP3 tool code, work these documents forward.
If they don't exist yet and the task warrants them, create them; if they're
stale, update them as part of the change.

## Reference files

- `references/sdk-facts.md` — verified hard constraints with source citations.
  Read before writing/reviewing tool code or asserting any SDK fact.
- `references/vetting.md` — Tool Library category rules, the defense-doc
  template, and the submission checklist. Read when assessing a new idea's
  category risk, defending a tool, or preparing to submit.
