---
name: light-sdk-reference
description: 'Exact API reference for the Light Phone 3 SDK (lightphone/light-sdk), generated from source: every public class, function, Compose component and property in sdk:client, sdk:ui, sdk:shared and the build plugin, with its signature, annotations and KDoc; the plugin''s scan rules and dependency allow-list verbatim; the official docs; and the examples index. Use when you need the exact name, parameters or behaviour of an SDK symbol (LightScreen, LightScreenViewModel, LightTextField, LightBottomBar, LightModal, LightIcon, @LightJob, lighttool.toml fields), when checking whether an import, dependency or Gradle plugin will pass the scan, or when lp3-tool-dev''s facts might be out of date. lp3-tool-dev carries the judgment and house conventions; this skill is the lookup table it should check against.'
---

# Light SDK reference

Generated from `lightphone/light-sdk` source by `scripts/generate.py`. Nothing
under `references/` is written by hand, so it is exactly as current as its last
generation: `references/VERSION` says which sdkVersion and commit. The SDK is
MIT-licensed by The Light Phone, and `references/LICENSE` is its license, copied
on every run: keep it with these files.

## Look things up in this order

1. **`references/index.md`** — one line per public declaration
   (`Qualified.name kind — module — file`). Grep it first:
   `grep -i "textfield" references/index.md`.
2. **`references/api/<module>.md`** — the full entry: source signature (default
   values included), annotations such as `@Composable`, and the KDoc. Sections
   are per source file, in the order the index names.
   - `client` — framework: `LightScreen`, view models, jobs, permissions, storage
   - `ui` — the `sdk:ui` Compose components tools must build screens from
   - `shared` — types shared with LightOS
   - `plugin` — the Gradle plugin, including the `lighttool.toml` model
3. **`references/toolchain-rules.md`** — `BLOCKED_IMPORTS`,
   `BLOCKED_CODE_PATTERNS`, `ALLOWED_PLUGINS`, `ALLOWED_KSP_PROCESSORS`, the
   build-script bans and `allowed-dependencies.txt`, copied verbatim from the
   plugin. Whether something passes the scan is a lookup here, not a guess.
4. **`references/docs/`** — the SDK's own docs: tool metadata, signing and trust,
   the LightOS emulator, sideloading, Tool Manager file transfer, backups, design
   decisions. `docs/client-primitives.md` is the client module's README.
5. **`references/examples.md`** — the example tools in the SDK repo and their
   source files; open the closest one before inventing a pattern.

## Two version traps

- **This reference tracks upstream; a tool repo vendors its own copy.** A tool
  repo's `gradle.properties` `sdkVersion` can lag `references/VERSION` by
  several releases. A symbol here may not exist in that repo's vendored `sdk/`
  yet, or may have a different signature. When the versions differ, confirm in
  the tool repo's own `sdk/` before writing code against it, and consider
  syncing first (the `sync-resolve` skill, `docs/SYNCING.md`).
- **When this skill and `lp3-tool-dev/references/sdk-facts.md` disagree,** the
  generated file is the newer evidence. Check the source line it cites, then
  correct the facts file and its "verified" stamp. Do not split the difference.

## Regenerate

From the root of `light-workspace`, where this skill's source lives:

```bash
git -C ~/Projects/light-sdk-upstream pull   # or clone lightphone/light-sdk anywhere
python3 plugins/light-sdk-reference/skills/light-sdk-reference/scripts/generate.py ~/Projects/light-sdk-upstream
git diff --stat plugins/light-sdk-reference/skills/light-sdk-reference/references   # a diff means the SDK changed
```

The script is stdlib-only and deterministic: the same commit always produces
identical files. Regenerate after every upstream release you sync, and commit
the result together with the sync.

## Limits

The extractor is a line-oriented approximation of Kotlin, not a compiler. It
skips `private`, `internal` and `override` declarations and everything inside
function bodies. A missing or odd-looking entry means "open the source file the
index names", never "the API does not exist".
