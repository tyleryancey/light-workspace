# Build-plugin rules (verbatim)

_Generated from `lightphone/light-sdk` @ `f42dc89cbe4b` (2026-12-17), sdkVersion **0.4.7**. Do not edit by hand: rerun `scripts/generate.py`._

These are the constants the `com.thelightphone.light-sdk` Gradle plugin enforces at build time, copied from source. When this file and `lp3-tool-dev/references/sdk-facts.md` disagree, this file is the newer evidence; re-verify and update the facts file.

Source: `plugin/src/main/kotlin/com/thelightphone/plugin/LightSdkPlugin.kt`

## SDK_MODULES

```kotlin
val SDK_MODULES = setOf("client", "shared", "ui", "server", "emulator")
```

## DYNAMIC_VERSION_MARKERS

```kotlin
private val DYNAMIC_VERSION_MARKERS =listOf("+", "[", "]", "(", ")", ",")
```

## ALLOWED_PLUGINS

```kotlin
val ALLOWED_PLUGINS = setOf(
    "com.android.application",
    "com.android.library",
    "org.jetbrains.kotlin.android",
    "org.jetbrains.kotlin.jvm",
    "org.jetbrains.kotlin.plugin.compose",
    "org.jetbrains.kotlin.plugin.serialization",
    "com.google.devtools.ksp",
    "com.thelightphone.light-sdk",
)
```

## INTERNAL_CONFIG_PREFIXES

```kotlin
val INTERNAL_CONFIG_PREFIXES = listOf(
    "_internal-",
    "androidJdk",
    "composeMappingProducer",
    "kotlin-extension",
    "kotlinBuildTools",
    "kotlinCompiler",
    "kotlinKlib",
    "kotlinNative",
    "kotlinInternalAbi",
    "kspPlugin",
    "lintChecks",
    "lintPublish",
)
```

## ALLOWED_KSP_PROCESSORS

```kotlin
val ALLOWED_KSP_PROCESSORS = setOf(
    "androidx.room:room-compiler",
)
```

## BLOCKED_IMPORTS

```kotlin
val BLOCKED_IMPORTS = listOf(
    "android.app.",
    "android.content.Context",
    "android.content.Intent",
    "android.content.ComponentName",
    "android.content.BroadcastReceiver",
    "android.content.ContentProvider",
    "android.content.ServiceConnection",
    "androidx.compose.ui.platform.LocalContext",
    "androidx.compose.ui.platform.LocalView",
    "androidx.compose.ui.platform.LocalLifecycleOwner",
    "androidx.lifecycle.compose.LocalLifecycleOwner",
    "androidx.activity.",
    "androidx.appcompat.",
    "java.lang.reflect.",
    "java.lang.invoke.",
    "kotlin.reflect.",
)
```

## BLOCKED_CODE_PATTERNS

```kotlin
val BLOCKED_CODE_PATTERNS = listOf(
    Regex("""\bLocalContext\b""") to "LocalContext is not allowed — use LightScreen APIs instead",
    Regex("""\bLocalView\b""") to "LocalView is not allowed — use LightScreen APIs instead",
    Regex("""\bLocalActivity\b""") to "LocalActivity is not allowed — use LightScreen APIs instead",
    Regex("""\bLocalLifecycleOwner\b""") to "LocalLifecycleOwner is not allowed — use LightScreen APIs instead",
    Regex("""\bas\??\s+(?:\w+\.)*\w*Activity\b""") to "Casting to Activity is not allowed",
    Regex("""\bas\??\s+(?:\w+\.)*(?:Context|ContextWrapper|ContextThemeWrapper|Application|Service|ContentProvider|BroadcastReceiver)\b""") to "Casting to Android framework type is not allowed",
    Regex("""\bstartActivity\s*\(""") to "startActivity() is not allowed — use LightScreen.navigateTo() instead",
    Regex("""\bstartService\s*\(""") to "startService() is not allowed",
    Regex("""\bbindService\s*\(""") to "bindService() is not allowed",
    Regex("""\bregisterReceiver\s*\(""") to "registerReceiver() is not allowed",
    Regex("""\bgetSystemService\s*\(""") to "getSystemService() is not allowed",
    Regex("""\bcontentResolver\b""") to "contentResolver access is not allowed",
    Regex("""\bgetBaseContext\s*\(""") to "getBaseContext() is not allowed",
    Regex("""\battachBaseContext\s*\(""") to "attachBaseContext() is not allowed",
    Regex("""\bcreatePackageContext\s*\(""") to "createPackageContext() is not allowed",
    Regex("""\bcreateConfigurationContext\s*\(""") to "createConfigurationContext() is not allowed",
    Regex("""\bcreateDeviceProtectedStorageContext\s*\(""") to "createDeviceProtectedStorageContext() is not allowed",
    Regex("""\bcreateContextForSplit\s*\(""") to "createContextForSplit() is not allowed",
    Regex("""\bcreateAttributionContext\s*\(""") to "createAttributionContext() is not allowed",
    Regex("""\bcreateWindowContext\s*\(""") to "createWindowContext() is not allowed",
    Regex("""\bcreateDisplayContext\s*\(""") to "createDisplayContext() is not allowed",
    Regex("""\b\.javaClass\b""") to "Reflection is not allowed",
    Regex("""\b\.java\s*\.\s*\w""") to "Reflection is not allowed",
    Regex("""\bClass\s*\.\s*forName\s*\(""") to "Reflection is not allowed",
    Regex("""\b\.getDeclaredMethod\s*\(""") to "Reflection is not allowed",
    Regex("""\b\.getMethod\s*\(""") to "Reflection is not allowed",
    Regex("""\b\.getDeclaredField\s*\(""") to "Reflection is not allowed",
    Regex("""\b\.getField\s*\(""") to "Reflection is not allowed",
    Regex("""\bMethodHandles\b""") to "java.lang.invoke.MethodHandles is not allowed",
)
```

## UNIVERSAL_BUILD_SCRIPT_PATTERNS

```kotlin
val UNIVERSAL_BUILD_SCRIPT_PATTERNS = listOf(
    Regex("""\bbuildscript\s*\{""") to "buildscript {} block not allowed",
    Regex("""\bresolutionStrategy\b""") to "resolutionStrategy not allowed",
    Regex("""\bdependencySubstitution\b""") to "dependencySubstitution not allowed",
    Regex("""\bapply\s*\(\s*plugin""") to "apply(plugin = ...) not allowed — use the plugins {} block",
    Regex("""\bapply\s*\(\s*from""") to "apply(from = ...) not allowed — external scripts are not permitted",
    Regex("""\bapply\s*<""") to "apply<...>() not allowed — use the plugins {} block",
    Regex("""\bpluginManager\s*\.\s*apply\b""") to "pluginManager.apply() not allowed — use the plugins {} block",
    Regex("""(?<![.\w])apply\s*\{""") to "apply {} block not allowed — use the plugins {} block",
    Regex("""\bsrcDirs?\s*\(""") to "custom source directories (srcDir/srcDirs) are not allowed",
)
```

## CONSUMER_BUILD_SCRIPT_PATTERNS

```kotlin
val CONSUMER_BUILD_SCRIPT_PATTERNS = listOf(
    Regex("""\bapplicationId\s*=""") to "applicationId must be declared in lighttool.toml, not the build script",
    Regex("""\bversionCode\s*=""") to "versionCode must be declared in lighttool.toml, not the build script",
    Regex("""\bversionName\s*=""") to "versionName must be declared in lighttool.toml, not the build script",
    Regex("""\bnamespace\s*=""") to "namespace is derived from tool.id in lighttool.toml and may not be set in the build script",
)
```

## allowed-dependencies.txt

Source: `plugin/src/main/resources/com/thelightphone/plugin/allowed-dependencies.txt`

```text
# Dependencies a tool may declare. Shared with the server-side builder, which
# approves native libraries only from AARs matching these entries.
#
# An entry without ":" matches that group and its subgroups (androidx.room
# matches androidx.room and androidx.room.foo, not androidx.roomx). An entry
# with ":" matches that artifact and artifacts extending it with "-"
# (org.jetbrains.kotlinx:kotlinx-coroutines matches kotlinx-coroutines-core).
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
