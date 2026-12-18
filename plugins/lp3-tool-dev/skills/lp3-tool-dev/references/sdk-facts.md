# Verified SDK & toolchain facts

Every claim here was checked against SDK source. Paths are relative to the
`light-sdk` repo root. When a fact goes stale, fix source first, then update the
fact **and its citation** here — re-verification should always be a `grep`,
never a guess.

**These facts are for v0.4.7. A tool repo builds against its own copy of the
SDK**, so check `sdkVersion` in its `gradle.properties` first. If it isn't
`0.4.7`, confirm each fact in that repo's own `plugin/` and `sdk/` before relying
on it. "What changed since the July snapshot" below lists rules to un-learn for
v0.4.7; a repo on an older SDK may still be under the old ones.

Snapshot verified: **13 December 2026**, against `lightphone/light-sdk` tag
`v0.4.4` (commit `24301e9`, released 2026-12-11). **Carried to tag `v0.4.7`**
(commit `f42dc89`, released 2026-12-17) **on 17 December 2026**, by diff: 30
files differ between the two tags. Every fact here that cites one of those
files was re-read at v0.4.7 and is corrected or marked below. Every other fact
cites a file that is byte-identical at both tags, so it stands as verified on
13 December. Nothing was re-run on the device for v0.4.7. The radar
spike's findings (§8 to §10, §13) were merged in on 18 December 2026, and the
source lines they cite were re-read at v0.4.7. Previous snapshot: July
2026, `plugin-0.0.12`.

Lines that cite *mail-spike evidence §n* refer to
`_notes/mail-spike-2026-12-17.md`: scan and device observations made on 17
December 2026 with a probe tool (`dev.tyler.mailprobe`).

A fact marked *(carried forward)* was true in July and its mechanism is still
in source, but it was not re-run for this snapshot. A fact marked *verified on
a device* was seen on a real LP3 (LightOS is closed source); it carries the
build and date it was seen on.

## What changed since v0.4.4 (v0.4.5 to v0.4.7, 17 December 2026)

Nothing in the scan rules, the permission list or the dependency allow-list:
`LightSdkPlugin.kt`, `LightToolMetadata.kt` and `allowed-dependencies.txt` are
the same blobs at v0.4.4, v0.4.6 and v0.4.7 (`ed516a9`, `9fca90f`, `1fac867`),
so §2 to §8 stand unchanged. `tool/`, `docs/`, `TOOL_GUIDELINES.md`,
`CONTRIBUTING.md`, the root build scripts and `sdk/ui`'s manifest did not
change either. The 30 files that did: 11 in `sdk/client` (audio, one new
`LightSettings.kt`, README, build script), 8 in `examples/`, 2 each in
`plugin/` (`ManifestGenerator.kt` and its test), `sdk/ui`, `sdk/server` and
`sdk/emulator`, and one each of `sdk/shared`, `gradle.properties` and
`gradle/libs.versions.toml`.

- **`sdkVersion` is `0.4.7`.** §1
- **v0.4.5: live stream titles.** `LightStreamDisplay` and
  `LightPlayerSpec.streamDisplay`. §13
- **v0.4.6: `LightActivity` is kept across configuration changes.** The
  generated manifest now sets `android:configChanges` on it. §9, §12
- **v0.4.6: resize fixes** inside `LightScrollView.kt` and
  `LightProgressBar.kt`. No signature in `sdk:ui` changed.
- **v0.4.7: `openBluetoothSettings()`**, with
  `LightServiceMethod.OpenBluetoothSettings`. §13

Added the same day from the mail probe. These are not version changes; they
were true at v0.4.4 and are true at v0.4.7:

- The scan's split on `;` ignores string literals. §2
- Socket, TLS, crypto and Keystore imports pass the scan: tested, where §3
  only inferred it. §3
- Six undeclared permissions reach every tool, not two. §9
- A tool's own TLS socket checks no hostname unless asked; character-set
  names resolve differently on the device. §12

## What changed since the July snapshot

Un-learn these first; each is detailed in its section.

- **`minSdk` is 34 and `targetSdk` is 34** (were 33 and 36). `compileSdk` is
  still 36. §1
- **No GitHub Packages credentials.** The keyboard and tool-manager libraries
  now come from JitPack. §1
- **The dependency allow-list is a resource file and has grown.**
  `kotlinx-datetime` is now allowed; so are `androidx.media3`, Bouncy Castle,
  ZXing core, sol4k and Trixnity. Matching is no longer a bare `startsWith`. §6
- **Dynamic and snapshot versions are rejected.** §6
- **`serverPackage` must be `com.lightos`** unless you pass
  `-DlightSdk.allowAltServerPackage=true`. The emulator package no longer
  builds without the flag. §8
- **`permissions` is optional; new optional fields** `capabilities`,
  `orientation`, `largeHeap`. Three permissions added: `READ_MEDIA_IMAGES`,
  `READ_MEDIA_VIDEO`, `READ_CONTACTS`. §8
- **Tool ids under `*.lightphone.*` / `*.thelightphone.*` are reserved.** §8
- **The resolved-dependency check is now a task hooked to `preBuild`**, not a
  configure-time step, and it skips test configurations. §2
- **A missing `@InitialScreen` is a runtime crash, not a KSP error**; a missing
  `@EntryPoint` is legal. §12
- **New client surface:** audio (player, recorder, raw PCM capture, voice),
  media library, contacts, notifications, alerts, NFC, file share, location
  service methods, `readAsset`, `filesDir`. §13
- **Native libraries are only signed if they come from an allow-listed AAR.**
  §14
- **`TOOL_GUIDELINES.md` now exists in the repo** and states the vetting
  criteria; the repo's root `CLAUDE.md` is gone. §15
- **LightOS greys the whole display itself** (Android colour correction in
  monochrome mode). An earlier version of this file said grayscale was only
  the tool's discipline. Added 15 December 2026 from a device, not from
  source. §11
- **Location on a real LP3 does not behave like the SDK's emulator.** A live
  fix needs `ACCESS_FINE_LOCATION` (coarse is refused), and a fix can be hours
  old. Added 17 December 2026 from a device. §13

## Contents

1. Toolchain & Gradle invariants
2. The plugin scan — what it walks and how it matches
3. Blocked imports
4. Blocked code patterns
5. Build-script bans
6. Dependency allow-list
7. Plugin & KSP allow-lists
8. `lighttool.toml` — fields, patterns, permissions, capabilities
9. Manifest & metadata generation
10. `kotlin.test` conventions
11. `sdk:ui` component sharp edges
12. SDK client framework invariants
13. SDK client surface (what a tool can reach)
14. Build server, signing, native libraries, install tiers
15. Guidelines, contribution route, doc drift

---

## 1. Toolchain & Gradle invariants

- **JDK 17.** `export JAVA_HOME=$(/usr/libexec/java_home -v 17)` before any
  `./gradlew` call. `jvmTarget = "17"`; the plugin itself builds with
  `jvmToolchain(17)`. Verified against: root `build.gradle.kts` `ext[...]`,
  `plugin/build.gradle.kts`.
- **`minSdk = 34`, `targetSdk = 34`, `compileSdk = 36`.** Verified against:
  root `build.gradle.kts` `ext[...]`. (July: 33 / 36 / 36.)
- **SDK version lives in `gradle.properties`** as `sdkVersion=0.4.7` (`0.4.4`
  at the 13 December snapshot). The build server picks its builder image from
  it, so a tool repo must keep the file. Verified against: `gradle.properties`
  at v0.4.7, `docs/repo/README.md` "Required files".
- **Library versions the SDK is built against:** AGP 8.12.3, Kotlin 2.3.20,
  KSP 2.3.6, Compose BOM 2026.03.01, Room 2.7.0, media3 1.10.1, Ktor 3.4.2,
  kotlinx-datetime 0.8.0. Verified against: `gradle/libs.versions.toml`. All
  eight are the same at v0.4.7; the catalog's one addition since v0.4.4 is
  `kotlinx-coroutines-test` 1.10.2, a test dependency of `:sdk:client` itself.
- **Standard commands.** Unit tests: `./gradlew :tool:testDebugUnitTest`.
  Build + run the plugin scan: `./gradlew :tool:assembleDebug`. The PR gate is
  `./gradlew check --stacktrace`. Verified against:
  `.github/workflows/pr-check.yml`.
- **`clean` must be a separate invocation** *(carried forward)*. Run
  `:tool:clean` on its own, then `:tool:assembleDebug :tool:testDebugUnitTest`.
  The generated manifest is written at configure time under
  `build/generated/light-sdk/`, so a combined `clean assembleDebug` deletes it
  before AGP reads it. Mechanism verified against: `LightSdkPlugin.kt`
  (`applyToolMetadata`).
- **Repositories are `google()`, `mavenCentral()` and JitPack.** No GitHub
  Packages credentials are needed any more: the keyboard is
  `com.github.lightphone:light-keyboard` and the tool manager is
  `com.github.lightphone.light-tool-manager:*`, both from JitPack. Verified
  against: `settings.gradle.kts`, `gradle/libs.versions.toml`.
- **Release builds are minified and resource-shrunk**
  (`isMinifyEnabled = true`, `isShrinkResources = true`,
  `proguard-android-optimize.txt`). Verified against: `tool/build.gradle.kts`.
- **Emulator.** Use an API 34 AVD without Google Play Services, 1080 x 1240,
  3.92". To connect a tool to the LightOS emulator, set
  `serverPackage = "com.thelightphone.sdk.emulator"` **and** build with
  `-DlightSdk.allowAltServerPackage=true`. Verified against: `README.md`,
  `docs/system_app/README.md` §9, `tool/lighttool.toml`.

## 2. The plugin scan — what it walks and how it matches

Verified against: `plugin/src/main/kotlin/com/thelightphone/plugin/LightSdkPlugin.kt`
and `ValidateResolvedDependenciesTask.kt`.

- **Runs at Gradle *configure* time** via `project.afterEvaluate(::validate)`,
  so violations surface on *any* gradle invocation against the module.
  `validate` checks, in order: the build script, source files, declared
  dependencies, then (tools only) no hand-written manifest and no Java sources.
- **Scans consumer (tool) modules only.** `SDK_MODULES` is
  `client, shared, ui, server, emulator`; `validateSourceFiles` returns early
  for those names.
- **Walks all of `tool/src/`, including test sources**
  (`projectDir.resolve("src").walkTopDown()` filtered to `.kt`). A banned token
  in `src/test/**` fails the build exactly like one in `src/main/**`.
- **`.java` source files are rejected outright** in tool modules
  (`findJavaSourceViolations`).
- **Source matching is per line, split on `;`** (`findSourceLineViolations`):
  - A statement starting with `import ` is checked against the blocked import
    prefixes (`importPath.startsWith(blocked)`), then skipped for patterns.
  - A statement whose *trimmed text starts with* `//`, `*`, or `/*` is skipped.
  - Otherwise every blocked code pattern runs via `containsMatchIn`.
  - **Consequence:** a banned token inside a **string literal**, or in a
    **trailing comment** on a code line, is **not** exempt. Only a statement
    that *begins* with a comment marker is safe.
  - The split on `;` ignores string literals as well: `"utf-8;"` in a probe
    was cut into two statements (and still passed). Worth knowing when a
    violation's line looks odd (mail-spike evidence §11).
- **Build-script matching strips comments first** (`findBuildScriptViolations`),
  so comments in `build.gradle.kts` are safe. Asymmetric with source scanning.
- **Declared dependencies are checked at configure time**
  (`validateDeclaredDependencies`) on every declarable configuration, test
  configurations included. File/jar dependencies are rejected; project
  dependencies are skipped; the plugin's own jar on `ksp` is the one allowed
  file dependency.
- **Resolved dependencies are checked by a task**,
  `lightSdkValidateDependencies`, which `preBuild` depends on
  (`registerResolvedDependencyCheck`). It flags a first-level module that is
  neither allow-listed nor a transitive of an allow-listed module ("possible
  substitution"). Test configurations are skipped there because they never
  reach the APK. Transitives of an allowed module are permitted.

## 3. Blocked imports

`BLOCKED_IMPORTS` — an import is rejected if its path **starts with** any of
these. Unchanged since July. Verified against: `LightSdkPlugin.kt`.

```
android.app.
android.content.Context
android.content.Intent
android.content.ComponentName
android.content.BroadcastReceiver
android.content.ContentProvider
android.content.ServiceConnection
androidx.compose.ui.platform.LocalContext
androidx.compose.ui.platform.LocalView
androidx.compose.ui.platform.LocalLifecycleOwner
androidx.lifecycle.compose.LocalLifecycleOwner
androidx.activity.
androidx.appcompat.
java.lang.reflect.
java.lang.invoke.
kotlin.reflect.
```

`android.content.Context` and its siblings are blocked by exact-name prefix, so
other `android.content.*` classes are not blocked by this list — but check the
code patterns before relying on any of them. Nothing on this list blocks plain
arithmetic or `java.io`, `java.nio`, `java.time` imports. (Inference, not
tested: other `android.*` packages are not blocked by name either, but most of
their APIs need a `Context` or a system service, which §4 does block.)

Tested on 17 December 2026: a probe tool with these imports passed the scan
and compiled at v0.4.4, v0.4.6 and v0.4.7. `java.net.Socket`,
`InetSocketAddress`; `javax.net.ssl.SSLSocket`, `SSLSocketFactory`,
`SNIHostName`, `SNIServerName`, `SSLException`; `java.security.KeyStore`,
`java.security.cert.X509Certificate`; `javax.crypto.Cipher`, `KeyGenerator`,
`SecretKeyFactory`, `spec.GCMParameterSpec`;
`android.security.keystore.KeyGenParameterSpec`, `KeyInfo`, `KeyProperties`;
`java.util.Base64`; `java.nio.charset.Charset`; `android.util.Log`. So a tool
can open its own TLS socket and use the Android Keystore without tripping this
list (mail-spike evidence §4, §15, §16).

## 4. Blocked code patterns

`BLOCKED_CODE_PATTERNS` — regexes matched against each non-comment statement.
Unchanged since July. Verified against: `LightSdkPlugin.kt`.

| What it catches | Regex intent |
| --- | --- |
| `LocalContext`, `LocalView`, `LocalActivity`, `LocalLifecycleOwner` | bare word |
| Casting to `Activity` | `as? …Activity` |
| Casting to framework types | `as? …Context/ContextWrapper/ContextThemeWrapper/Application/Service/ContentProvider/BroadcastReceiver` |
| `startActivity(`, `startService(`, `bindService(`, `registerReceiver(` | call |
| `getSystemService(` | call |
| `contentResolver` | bare word |
| `getBaseContext(`, `attachBaseContext(`, and seven `createXContext(` variants | call |
| Reflection: `.javaClass`, `.java.<word>`, `Class.forName(`, `.getDeclaredMethod(`, `.getMethod(`, `.getDeclaredField(`, `.getField(`, `MethodHandles` | see below |

**Reflection nuance:** `.javaClass` is banned by `\b\.javaClass\b`, and `.java`
followed by `.word` is banned by `\b\.java\s*\.\s*\w`. A **bare `::class.java`**
does *not* match and is allowed where the SDK requires it (a `viewModelClass`).
`foo::class.java.name` matches and fails.

## 5. Build-script bans

Unchanged since July. Verified against: `LightSdkPlugin.kt`
(`UNIVERSAL_BUILD_SCRIPT_PATTERNS`, `CONSUMER_BUILD_SCRIPT_PATTERNS`,
`PLUGIN_ID_PATTERN`). Comments are stripped before matching (§2).

**Everywhere (SDK modules + tools):** no `buildscript {}`, no
`resolutionStrategy`, no `dependencySubstitution`, no `apply(plugin=…)` /
`apply(from=…)` / `apply<…>()` / `pluginManager.apply` / bare `apply {}` (use the
`plugins {}` block), no custom `srcDir`/`srcDirs`. Any plugin id used must be in
the plugin allow-list (§7).

**Tools only:** `applicationId =`, `versionCode =`, `versionName =`, and
`namespace =` are all rejected — they come from `lighttool.toml` (§8–§9).

## 6. Dependency allow-list

The list now lives in a resource file shared with the server-side builder.
Verified against:
`plugin/src/main/resources/com/thelightphone/plugin/allowed-dependencies.txt`
and `LightSdkPlugin.isAllowedCoordinate`.

```
org.jetbrains.kotlin:kotlin-stdlib
org.jetbrains.kotlin:kotlin-test
androidx.compose
androidx.activity:activity-compose
androidx.annotation
org.jetbrains.kotlinx:kotlinx-coroutines
androidx.lifecycle
androidx.datastore
com.squareup.okhttp3:okhttp
io.ktor
org.jetbrains.kotlinx:kotlinx-serialization
org.jetbrains.kotlinx:kotlinx-io
org.jetbrains.kotlinx:kotlinx-datetime
org.unifiedpush.android:connector
androidx.core:core-splashscreen
com.thelightphone.lp3keyboard
com.thelightphone.toolmanager
com.github.lightphone:light-keyboard
com.github.lightphone.light-tool-manager
androidx.room
androidx.work
androidx.startup
androidx.media3
io.github.david-allison:anki-android-backend
org.bouncycastle:bcprov-jdk18on
com.google.zxing:core
org.sol4k:sol4k
org.sol4k:tweetnacl
org.sol4k:utilities
de.connect2x.trixnity:trixnity-client
de.connect2x.trixnity:trixnity-client-repository-room
de.connect2x.trixnity:trixnity-client-media-okio
de.connect2x.trixnity:trixnity-client-cryptodriver-libolm
```

- **Matching rule (changed).** An entry **without** `:` matches that group and
  its subgroups (`androidx.room` matches `androidx.room` and `androidx.room.foo`,
  not `androidx.roomx`). An entry **with** `:` matches that artifact and
  artifacts extending it with `-` (`…:kotlinx-coroutines` matches
  `kotlinx-coroutines-core`).
- **Exact versions only.** `+`, ranges (`[`, `]`, `(`, `)`, `,`), `latest.*`
  and `-SNAPSHOT` are rejected (`findVersionViolation`).
- **Not on the list → not allowed.** There is **no ML runtime** on it: no
  LiteRT / TensorFlow Lite, no ONNX Runtime, no ML Kit, no CameraX. The path
  for a missing library is a feature request or PR on `lightphone/light-sdk`
  (§15), **not** a local workaround.
- `kotlinx-datetime` **is** allowed now; `java.time` also still works at
  `minSdk 34` with no desugaring.

## 7. Plugin & KSP allow-lists

Unchanged since July. Verified against: `LightSdkPlugin.kt`.

**`ALLOWED_PLUGINS`:**
```
com.android.application
com.android.library
org.jetbrains.kotlin.android
org.jetbrains.kotlin.jvm
org.jetbrains.kotlin.plugin.compose
org.jetbrains.kotlin.plugin.serialization
com.google.devtools.ksp
com.thelightphone.light-sdk
```

**`ALLOWED_KSP_PROCESSORS`:** only `androidx.room:room-compiler`. The plugin
self-adds its own jar to `ksp` to run the `LightSdkRegistry` processor — the
only allowed file dependency on a `ksp` configuration.

## 8. `lighttool.toml` — fields, patterns, permissions, capabilities

Verified against: `plugin/src/main/kotlin/com/thelightphone/plugin/LightToolMetadata.kt`
(`LightToolMetadata`, `LightToolPolicy`) and `docs/tool_metadata/README.md`.
File name is `lighttool.toml`, max 32 KiB, under a `[tool]` table.

| Field | Required | Rule |
| --- | --- | --- |
| `id` | yes | `^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$` — lowercase dotted package id, ≥2 segments. Permanent once published; `namespace` and `applicationId` derive from it. |
| `label` | yes | `^[^\x00-\x1f<>]{1,50}$` — 1–50 printable chars, no `<`, `>`, or control chars. |
| `versionCode` | yes | integer `1 .. 2_100_000_000`. The build server rejects a build whose code is not above the last published one. |
| `versionName` | yes | `^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$` — strict `major.minor.patch`, no pre-release or build suffix. |
| `serverPackage` | yes | same dotted-id pattern, and **must equal `com.lightos`** unless `-DlightSdk.allowAltServerPackage=true` is passed. The builder never passes it. |
| `permissions` | no | list; each must be in `ALLOWED_PERMISSIONS`; no duplicates. Absent means empty. `[]` still reads best in review. |
| `capabilities` | no | list; each must be in `ALLOWED_CAPABILITIES`; no duplicates. |
| `orientation` | no | only `"portrait"`. Omit for no lock. |
| `largeHeap` | no | boolean; absent means false. Sets `android:largeHeap="true"`. |

- **Reserved ids.** An id whose *second* segment is `thelightphone` or
  `lightphone` (`com.lightphone.*`, `org.thelightphone.*`) only warns locally,
  but the dashboard won't register it and the build server rejects it.
  (`LightToolPolicy.isReservedToolId`.)
- **Drift to watch:** `versionName = "1.0"` fails the semver regex (needs
  `1.0.0`).

**`ALLOWED_PERMISSIONS`** (exact set, 14):
```
android.permission.INTERNET
android.permission.ACCESS_NETWORK_STATE
android.permission.WAKE_LOCK
android.permission.VIBRATE
android.permission.POST_NOTIFICATIONS
android.permission.CAMERA
android.permission.RECORD_AUDIO
android.permission.READ_MEDIA_AUDIO
android.permission.READ_MEDIA_IMAGES
android.permission.READ_MEDIA_VIDEO
android.permission.READ_CONTACTS
android.permission.ACCESS_FINE_LOCATION
android.permission.ACCESS_COARSE_LOCATION
android.permission.NFC
```

- `CAMERA`, `RECORD_AUDIO`, both location permissions and `NFC` auto-emit a
  matching `<uses-feature required="false">` (`PERMISSION_IMPLIED_FEATURES`).
- Declaring `ACCESS_FINE_LOCATION` also emits `ACCESS_COARSE_LOCATION`
  (`PERMISSION_IMPLIED_PERMISSIONS`). Both are on the list
  (`LightToolMetadata.kt:211–212`); the implied features and permission are at
  `:283–284` and `:294–295`. On a real LP3 a live fix needs fine (§13).

**`ALLOWED_CAPABILITIES`** (5). A capability owns the permissions it generates;
listing one of those under `permissions` fails with a message naming the
capability.

| Capability | What it generates |
| --- | --- |
| `detached-audio` | `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_MEDIA_PLAYBACK`, the `LightAudioService` declaration, and the marker `LightAudio.newPlayer` checks for detached playback. |
| `audio-dash` | adds `androidx.media3:media3-exoplayer-dash` at the SDK's media3 version. |
| `tool-manager-provider` | the exported `LightFileProvider` for Tool Manager file transfer. |
| `cleartext-http` | `android:usesCleartextTraffic="true"` (self-hosted servers on a home network). |
| `alerts` | `USE_EXACT_ALARM`, `POST_NOTIFICATIONS`, `RECEIVE_BOOT_COMPLETED`, and the `LightAlertReceiver`. `POST_NOTIFICATIONS` stays declarable on its own. |

## 9. Manifest & metadata generation

Verified against: `LightSdkPlugin.kt` (`applyToolMetadata`) and
`ManifestGenerator.kt`.

- The plugin **generates `AndroidManifest.xml`** into
  `build/generated/light-sdk/` from `lighttool.toml` on every configure, and
  points AGP's `sourceSets.main.manifest.srcFile` at it.
- A hand-written `src/main/AndroidManifest.xml` is **rejected** loudly.
- The plugin sets `namespace`, `applicationId`, `versionCode`, and
  `versionName` on AGP from the toml — which is why setting any of them in the
  build script is banned (§5).
- The generated manifest always declares `LightSdkApplication`, `LightActivity`
  (`singleTask`, the launcher activity) and `LightSdkReceiver`. Permissions are
  the union of declared, permission-implied and capability-implied ones.
- **From v0.4.6 the `LightActivity` entry also sets `android:configChanges`**
  (orientation, screenSize, screenLayout, smallestScreenSize, density,
  fontScale, fontWeightAdjustment, keyboard, keyboardHidden, navigation,
  uiMode, locale, layoutDirection), so those changes no longer recreate the
  activity. Verified against: `ManifestGenerator.kt` at v0.4.7 (upstream
  commit `d1af1f7`, PR #421), and seen in the merged manifest of a tool built
  at v0.4.6. Not checked on the device.
- **`:sdk:ui`'s own library manifest adds `CAMERA` and `VIBRATE` to every
  tool**, whether or not the tool scans a code. Still true at v0.4.7 (upstream
  issue #309 is closed, the declaration remains). Say so in a defense doc
  rather than let a reviewer find it. Verified against:
  `sdk/ui/src/main/AndroidManifest.xml`.
- **Four more arrive through `:sdk:client`'s dependencies:**
  `ACCESS_NETWORK_STATE` and `WAKE_LOCK` from
  `androidx.media3:media3-exoplayer:1.10.1` (`WAKE_LOCK` also from
  `androidx.work:work-runtime:2.10.0`), and `RECEIVE_BOOT_COMPLETED` and
  `FOREGROUND_SERVICE` from `work-runtime`. With the two above that is six
  undeclared permissions, so a tool that declares only `INTERNET` ships seven.
  List them in a defense doc too. `androidx.core:core` also adds the usual
  `<applicationId>.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`. Seen in the
  merged manifest (`tool/build/intermediates/merged_manifests/debug/`) at
  v0.4.4, v0.4.6 and v0.4.7, and in the package installed on the LP3 at
  v0.4.4; sources from
  `tool/build/outputs/logs/manifest-merger-debug-report.txt` at v0.4.4. A
  release build was not inspected (mail-spike evidence §6, §11, §15, §16).
- `manifestPlaceholders["sdkVersion"]` is forced to the SDK version the tool
  compiles against.
- `.so` files are never stripped (`jniLibs.keepDebugSymbols`), so packaged
  bytes match the source AAR for the signing check (§14).
- Builder-only flags: `-DlightSdk.unsigned=true` (clears signing configs),
  `-DlightSdk.abiFilters=arm64-v8a` (local builds keep every ABI),
  `-DlightSdk.toolOnly=true` (configures only what `:tool` needs).

## 10. `kotlin.test` conventions

*(Carried forward; `org.jetbrains.kotlin:kotlin-test` is still on the
allow-list.)*

- Imports are `kotlin.test.*` (`kotlin.test.Test`, `assertEquals`, `assertTrue`, …).
- **Message is the LAST argument:** `assertEquals(expected, actual, message?)`
  and `assertTrue(condition, message?)` — the reverse of JUnit4's message-first
  order.
- **`javax.imageio` does not resolve in `tool/src/test`.** Unit tests compile
  against the Android platform classes, which have no `javax.imageio`, so a
  test cannot decode a PNG fixture with `ImageIO`. A small reader on
  `java.util.zip.Inflater` and `CRC32` does it. Verified by a compile, 15
  December 2026, v0.4.4 scaffold: `:tool:compileDebugUnitTestKotlin FAILED`,
  `Unresolved reference 'imageio'`.

## 11. `sdk:ui` component sharp edges

Verified against files under
`sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/`.

- **`LightGrid` is a constants object, not a layout.**
  `object LightGrid { const val WIDTH = 27; const val HEIGHT = 31 }` plus
  `Float.gridUnitsAsDp()`, `Float.verticalGridUnitsAsDp()`,
  `Float.designVerticalPxToSp()/Dp()`. There is no `LightGrid()` container.
- **`LightTextField` is read-only display.** Signature is
  `(label, value, placeholder, onClick, modifier, labelModifier?, underlineStyleOverrides?)`
  — it takes no text-change callback. Its own doc: "Read-only field used in
  conjunction with LightTextInputEditor".
- **`LightTextInputEditor` is the real text input, and it's full-screen.** Two
  overloads: one driven by `keyboardOptionsFlow: StateFlow<KeyboardOptions>`,
  one by `viewModel: Lp3KeyboardViewModel<*>`. Both start
  `(title, state: TextFieldState, onSubmit, onBack, …)` and now also take
  `submitLabel`, `submitIcon`, `leftBottomBarItem`, `rightBottomBarItem`,
  `showBackButton`, `singleLine`, `password` (the flow overload adds
  `autoCapitalize` and `editorKey`). `examples/weather` is still the canonical
  usage pattern.
- **`LightFullscreenModal` cannot host a form.** It takes only
  `(message: String, onClose, modifier)`.
- **LightOS greys the whole display; the theme does not.**
  `LightThemeColors.Dark` / `.Light` are
  `LightColors(background, content, contentSecondary)`, read via
  `LightThemeTokens.colors`, and nothing in the SDK stops a `Color(...)` literal.
  The panel is a colour OLED. But on a real LP3, LightOS enables Android colour
  correction in monochrome mode, so the compositor shows every pixel as its
  luminance whatever the tool draws:
  - `adb shell settings get secure accessibility_display_daltonizer_enabled`
    prints `1`, and `adb shell settings get secure accessibility_display_daltonizer`
    prints `0` (monochromacy).
  - `adb shell dumpsys settings | grep daltonizer` shows both written by
    `pkg:com.lightos` with `defaultSystemSet:true`.
  - `adb shell dumpsys SurfaceFlinger | grep colorTransformMatrix` shows
    `colorTransformMatrix=[[0.213,0.715,0.072,0.000][0.213,0.715,0.072,0.000][0.213,0.715,0.072,0.000][0.000,0.000,0.000,1.000]]`:
    the same luminance weights on all three colour rows.

  What follows from it:
  - Hue never reaches the eye. Full-strength red, green, blue and yellow
    swatches were seen on the panel as dark grey, light grey, near-black and
    near-white, in that order. Colours of equal luminance cannot be told apart,
    and a colour scale ordered by hue is reordered by luminance.
  - The tool still has to choose its greys. A linear ramp that put 90% of its
    data between grey 138 and grey 177 (39 levels of 255) looked flat on the
    panel.
  - `adb exec-out screencap` reads the frame before the matrix: the same
    swatches come out in full colour in a screenshot. Convert a screenshot to
    luminance, or photograph the panel, before judging tone.

  *Verified on a device, not in source* (LightOS is closed): LP3 `TLP301`,
  Android 14, build `00WW_1_440000`, 15 December 2026, debug-signed SDK tool.
  Nothing under `sdk/`, `docs/` or `examples/` sets these settings
  (`grep -ri daltoniz` finds nothing), so do not expect the SDK emulator on an
  AVD to grey anything. Re-check with the three `adb` commands above. This
  matches `lightphone/light-sdk` issue #190, which reports that every SDK tool
  renders grey.
- **Other components now in the module:** `LightTopBar`, `LightBottomBar`,
  `LightBarButton`, `LightText`, `LightIcon`/`LightIcons`, `LightScrollView`,
  `LightProgressBar`, `LightClickable`, `LightModalManager`, `LightKeyHandler`,
  `LightCodeScanner` (QR), `LightNfcTapReader`, `LightExternalTextEntry`.
  For exact signatures use the `light-sdk-reference` skill.

## 12. SDK client framework invariants

Verified against `sdk/client/src/main/kotlin/com/thelightphone/sdk/`
(`LightScreen.kt`, `LightViewModel.kt`, `EntryPoint.kt`, `LightWork.kt`,
`LightActivity.kt`) and `plugin/.../LightSdkProcessor.kt`.

- Screens extend `LightScreen<ResultType, VM>` (abstract `createViewModel()`)
  or `SimpleLightScreen<ResultType>`; view models extend `LightViewModel<T>`.
  Navigate with `navigateTo(::SomeScreen) { result -> }`; return with
  `goBack(result)`. Screen hooks: `willShow`, `willHide`, `onAppPause`,
  `onScreenDestroy`. View-model hooks: `onScreenShow`, `onScreenHide`,
  `onAppPause`, `onBackPressed(): Boolean`.
- **`@InitialScreen`: at most one is enforced by KSP; exactly one is required
  at runtime.** More than one fails the KSP build. *Zero* compiles and then
  throws `IllegalStateException("No class annotated with @InitialScreen
  found")` at launch. (July's "zero fails the KSP build" is no longer true.)
- **`@EntryPoint`: zero or one `object : LightEntryPoint`.** More than one, or
  a class instead of an object, fails KSP. Hooks:
  `onToolCreate(serverData: StateFlow<LightServerData?>)` and
  `onPushNotification(data: ByteArray)`.
- Background work: a **top-level property**
  `@LightJob("key") val handler: LightJobHandler` (unique key), run with
  `LightWork.enqueue` / `enqueuePeriodic` (15-minute minimum, shorter rounds
  up); also `cancel`, `observe`, `getState`, `awaitCompletion`. `onToolCreate`
  receives no `SealedLightContext`, so schedule periodic jobs from the first
  screen's `onScreenShow`.
- The nav back stack and view models are **in-memory only** — process death
  loses them. Design every state to be rebuildable from durable storage.
  From v0.4.6 `LightActivity` is kept across configuration changes (§9);
  process death still loses both.
- Lint rules shipped with the SDK: `LightJobDetector`,
  `ActivityAccessDetector`, `LightAlertDismissDetector`
  (`lint-rules/src/main/kotlin/com/thelightphone/lint/`).
- **A tool that opens its own TLS socket must ask for the hostname check.** A
  bare `SSLSocket` verifies the certificate chain but not the name, unless
  `endpointIdentificationAlgorithm = "HTTPS"` is set; so on a desktop JVM and
  on the LP3. And on Android, setting `SSLParameters.serverNames` replaces the
  name that gets checked, which a desktop JVM does not do. Seen on the LP3 at
  v0.4.4 (mail-spike evidence §9a, §9b).
- **Character-set names do not resolve the same way on the LP3 and on a
  desktop JDK**, so a decoder picked by name needs a check on the device, not
  only a JVM test (mail-spike evidence §8a).

## 13. SDK client surface (what a tool can reach)

New since July. This is the "is it even reachable" index; for signatures use
the `light-sdk-reference` skill.

- **`SealedLightContext`** exposes `dataStore`, `filesDir`, `fileShare`,
  `notifications`, `media`, `contacts`, `connectivity`, `textEntry`, and
  **`readAsset(path): ByteArray`** (reads a bundled asset whole into memory).
  `buildDatabase(...)` builds a Room database. Verified against:
  `LightActivity.kt`, `LightDb.kt`.
- **A screen reaches its files folder as `lightContext.filesDir`.**
  `lightContext` is a `protected val` on `LightScreen`
  (`sdk/client/.../LightScreen.kt:23`), and `filesDir` is the app's own files
  folder (`LightActivity.kt:320`). An OkHttp disk cache works there:
  `Cache(File(lightContext.filesDir, "http-cache"), 32L * 1024 * 1024)`. On a
  device, returning to an earlier view served seven of seven radar frames from
  that cache with no request sent. *Verified on a device:* LP3 `TLP301`, build
  `00WW_1_440000`, 15 December 2026.
- **`SealedLightActivity`** exposes `vibrator`. Verified against:
  `LightActivity.kt`.
- **Audio** (`sdk/client/.../audio/`): `LightAudio.newPlayer`, `newRecorder`,
  `newCapture`, `newVoice`.
  - `LightAudioCapture.asFlow(): Flow<ShortArray>` gives **mono signed 16-bit
    PCM**; cancelling collection stops the microphone; the flow is conflated,
    so a slow collector gets the newest buffer and **drops the rest**.
  - `CaptureConfig(sampleRate = 48_000, bufferFrames = 256, source =
    MicSource.Unprocessed)`. `Unprocessed` bypasses AGC and noise suppression
    where the device supports it; `MicSource.Mic` always works.
  - Needs `RECORD_AUDIO`. `examples/audio-demo` shows player, recorder,
    capture and tone.
  - **New in v0.4.5:** `LightPlayerSpec.streamDisplay: LightStreamDisplay`,
    `Off` by default or `IcyTitle`. With `IcyTitle` a detached player shows
    the live ICY stream title in the system's now-playing display and keeps
    the item's artist. Ignored for attached playback. The SDK's own example:
    `LightPlayerSpec(playback = LightAudioPlayback.Detached, streamDisplay =
    LightStreamDisplay.IcyTitle)`. Verified against: `AudioTypes.kt`,
    `LightAudio.kt`, `sdk/client/README.md` at v0.4.7.
- **Media library** (`LightMedia.kt`): `loadImages`, `loadVideos`,
  `decodeImage`, `readItem` (raw bytes), and a `Video` composable. Needs
  `READ_MEDIA_IMAGES` / `READ_MEDIA_VIDEO`. This is read access to what is
  already on the phone.
- **Camera: QR scanning only.** `LightCodeScanner` is the only camera surface
  in `sdk:ui`; there is no preview or photo-capture API for tools. An upstream
  PR adding one (#423) was open on 2026-12-13. Still QR only at v0.4.7.
- **Location** is a LightOS service call, not a `LocationManager`:
  `LightServiceMethod.GetCurrentLocation` (latest cached fix: latitude,
  longitude, accuracyMeters, timestampMs — all nullable), `GetDefaultLocation`,
  `RequestLocationUpdates` (stays active while any tool asked in the last ~1
  minute), `ReleaseLocationUpdates`. Called with `callRemoteServiceMethod`.
  Verified against: `sdk/shared/.../LightServiceMethod.kt`,
  `examples/ui-demo/.../UiDemoLocationScreen.kt`. All four methods are still
  there at v0.4.7.
- **Location on a real LP3 differs from the SDK's emulator server** in two
  ways. Do not take `sdk/emulator/.../EmulatorLocationHelper.kt` as a guide to
  LightOS here; its check (`:59–69`) passes either location permission.
  - **A live fix needs `ACCESS_FINE_LOCATION` granted.** With only coarse
    granted, `GetCurrentLocation` and `RequestLocationUpdates` both return
    `Error(NoPermission)`, extra "location permission required", every time.
    It is the permission, not the signature: the same debug-signed build got
    fixes as soon as fine was granted.
  - **A fix can be stale.** `GetCurrentLocation` returned a cached fix 533 s
    old before any `RequestLocationUpdates`, and fixes 37 hours old in the
    first two polls after it, then fresh ones (accuracy 4 to 6 m). Read
    `timestampMs` and wait for a fresh fix. The emulator stores fixes only
    while some tool has asked within the last minute (`:41–57`).
  - The fix is far more precise than a weather or map tool needs: round it on
    receipt and do not store or log the full value.

  *Verified on a device:* LP3 `TLP301`, Android 14, build `00WW_1_440000`, 15
  December 2026, a debug-signed SDK tool, in three builds (none declared,
  coarse declared and granted, fine declared and granted).
- **Permission requests open LightOS's own screen.** `PermissionRequestLauncher`
  (`sdk/client/.../LightServiceConnection.kt:210–232`) asks LightOS for the
  component with `RequestPermissionComponent` and starts it. On a device it is
  `com.lightos/.sdk.LightSdkPermissionActivity`: "The tool: <label> is
  requesting permission to use: access fine location", with DENY and ACCEPT.
  It offered coarse and fine location to a debug-signed tool, and ACCEPT
  granted them. `GetPermission` (`checkPermission`, `:203`) reports Android's
  own grant state: `Denied` before ACCEPT, `Granted` after. *Verified on a
  device:* LP3 `TLP301`, build `00WW_1_440000`, 15 December 2026.
- **Bluetooth settings (new in v0.4.7):** `suspend fun
  openBluetoothSettings(): LightResult<Unit>` in `com.thelightphone.sdk` opens
  LightOS on its Bluetooth settings screen, through
  `LightServiceMethod.OpenBluetoothSettings`. It opens a settings screen; it
  is not a Bluetooth API. Verified against: `sdk/client/.../LightSettings.kt`,
  `sdk/shared/.../LightServiceMethod.kt`, `sdk/client/README.md` at v0.4.7.
- **Also present:** `LightNotifications`, alerts (`LightAlertScheduler`),
  `LightContacts`, `LightConnectivity`, `LightFileShare`, NFC, haptics, push
  (`LightPushManager`, UnifiedPush).
- **Examples to clone from:** `ui-demo`, `weather`, `authenticator`,
  `audio-demo`, `tool-manager-demo`. Verified against: `examples/README.md`,
  `settings.gradle.kts`.

## 14. Build server, signing, native libraries, install tiers

Verified against: `README.md` ("Submitting Your Tool", "Sharing Your Tool"),
`builder/README.md`, `docs/repo/README.md`, `docs/tool_signing/install_policy.md`.

- **Tools are built and signed by Light's server from a public git commit**,
  queued from the dashboard. A clean, guideline-compliant build returns a
  signed, shareable APK and creates a version in "pending approval".
- **Files the build server reads:** root `gradle.properties`,
  `tool/lighttool.toml`, `tool/build.gradle.kts`, `tool/src/main/` (or all at
  the repo root). Everything else is ignored; the tool is built against a
  pinned copy of the SDK.
- **Native libraries.** The signing service only signs an APK whose
  `lib/**.so` entries byte-match a `jni/**.so` from an AAR in the builder
  image's cache or from an AAR whose coordinates are on the dependency
  allow-list. A tool cannot ship its own `.so`, and a native-backed library
  reaches a tool only by being allow-listed. Default ABI is `arm64-v8a`.
- **Three install tiers** (device filter levels):
  1. *Light-approved* — Light-signed **and** approved in the trust bundle.
     This is the Tool Library.
  2. *SDK-built* — any Light-signed APK. Needs a clean server build; **no
     manual approval**.
  3. *Any tools* — any APK, sideloaded at the user's risk.
- A tool that passes the scan but is never approved still reaches tier 2.

## 15. Guidelines, contribution route, doc drift

- **`TOOL_GUIDELINES.md`** is the official statement of what gets approved.
  Its headings: Intentionality (no infinite feeds, no compulsive re-checking),
  Privacy (no analytics or tracking; disclose anything leaving the device), No
  Advertising, Open Source, SDK Compliance, Design, Longevity & Maintenance
  (prefer local over network; external dependencies must be trustworthy and
  resilient), Legal (third-party terms can sink an otherwise good tool).
  Approval is at Light's sole discretion. Read it alongside
  `references/vetting.md`.
- **Allow-list requests are feature requests.** `CONTRIBUTING.md` lists
  "requests to add open source third-party libraries or Android APIs to the
  build plugin's allow-list" under Feature Requests, which must be relevant to
  a meaningful share of users. Precedent for a library that carries native
  code: `io.github.david-allison:anki-android-backend` is on the list and is
  the dependency in the builder's own `native-tool` test fixture
  (`builder/tests/fixtures/native-tool/tool/build.gradle.kts`).
- **Questions about approval:** `tools@thelightphone.com` (`README.md`).
- **Doc drift, source wins:**
  - `README.md` says a view model should extend `LightScreenViewModel`. No
    such class exists; it is `LightViewModel`.
  - `README.md` still carries a "July 1, 2026 Update" banner about tooling not
    being ready; the dashboard build flow described below it is live.
  - The repo no longer has a root `CLAUDE.md`. Anything this skill once cited
    to it is re-cited above.
