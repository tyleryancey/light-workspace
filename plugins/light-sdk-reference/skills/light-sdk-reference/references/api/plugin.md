# Light SDK API: `plugin`

_Generated from `lightphone/light-sdk` @ `f42dc89cbe4b` (2026-12-17), sdkVersion **0.4.7**. Do not edit by hand: rerun `scripts/generate.py`._

The com.thelightphone.light-sdk Gradle plugin: lighttool.toml model, scan rules, manifest generation.

## Files

- [plugin/src/main/kotlin/com/thelightphone/plugin/DependencyViolations.kt](#pluginsrcmainkotlincomthelightphoneplugindependencyviolationskt) — `DependencyViolations`
- [plugin/src/main/kotlin/com/thelightphone/plugin/LightSdkPlugin.kt](#pluginsrcmainkotlincomthelightphonepluginlightsdkpluginkt) — `LightSdkPlugin`
- [plugin/src/main/kotlin/com/thelightphone/plugin/LightSdkProcessor.kt](#pluginsrcmainkotlincomthelightphonepluginlightsdkprocessorkt) — `LightSdkProcessor`, `LightSdkProcessorProvider`
- [plugin/src/main/kotlin/com/thelightphone/plugin/LightToolMetadata.kt](#pluginsrcmainkotlincomthelightphonepluginlighttoolmetadatakt) — `LightToolMetadata`, `LightToolMetadataException`, `LightToolPolicy`
- [plugin/src/main/kotlin/com/thelightphone/plugin/ManifestGenerator.kt](#pluginsrcmainkotlincomthelightphonepluginmanifestgeneratorkt) — `ManifestGenerator`
- [plugin/src/main/kotlin/com/thelightphone/plugin/ValidateResolvedDependenciesTask.kt](#pluginsrcmainkotlincomthelightphonepluginvalidateresolveddependenciestaskkt) — `ValidateResolvedDependenciesTask`

## plugin/src/main/kotlin/com/thelightphone/plugin/DependencyViolations.kt

Package `com.thelightphone.plugin`

### `DependencyViolations` (class)

```kotlin
class DependencyViolations
```

Collects dependency violations, reporting each one once with every
configuration it was found in.

#### `DependencyViolations.add` (fun)

```kotlin
fun add(configuration: String, violation: String)
```

#### `DependencyViolations.lines` (fun)

```kotlin
fun lines(): List<String>
```

## plugin/src/main/kotlin/com/thelightphone/plugin/LightSdkPlugin.kt

Package `com.thelightphone.plugin`

### `LightSdkPlugin` (class)

```kotlin
class LightSdkPlugin : Plugin<Project>
```

#### `LightSdkPlugin.Companion` (object)

```kotlin
companion object
```

#### `LightSdkPlugin.Companion.SDK_MODULES` (val)

```kotlin
val SDK_MODULES
```

#### `LightSdkPlugin.Companion.ALLOWED_DEPENDENCIES` (val)

```kotlin
val ALLOWED_DEPENDENCIES: Set<String>
```

#### `LightSdkPlugin.Companion.SDK_VERSION` (val)

```kotlin
val SDK_VERSION: String
```

#### `LightSdkPlugin.Companion.isAllowedCoordinate` (fun)

```kotlin
fun isAllowedCoordinate(group: String, name: String): Boolean
```

#### `LightSdkPlugin.Companion.isAllowedKspProcessor` (fun)

```kotlin
fun isAllowedKspProcessor(group: String, name: String): Boolean
```

#### `LightSdkPlugin.Companion.isTestConfig` (fun)

```kotlin
fun isTestConfig(name: String): Boolean
```

#### `LightSdkPlugin.Companion.formatViolations` (fun)

```kotlin
fun formatViolations(violations: List<String>, dependencyViolations: List<String>): String?
```

Builds the failure message, or null when there is nothing to report.
The allowlist is only useful next to dependency violations.

#### `LightSdkPlugin.Companion.findVersionViolation` (fun)

```kotlin
fun findVersionViolation(version: String?): String?
```

Returns why [version] is not an exact version, or null if it is (or
absent, e.g. supplied by a BOM). Dynamic versions resolve to
different code over time, so the builder refuses them.

#### `LightSdkPlugin.Companion.ALLOWED_PLUGINS` (val)

```kotlin
val ALLOWED_PLUGINS
```

#### `LightSdkPlugin.Companion.INTERNAL_CONFIG_PREFIXES` (val)

```kotlin
val INTERNAL_CONFIG_PREFIXES
```

#### `LightSdkPlugin.Companion.ALLOWED_KSP_PROCESSORS` (val)

```kotlin
val ALLOWED_KSP_PROCESSORS
```

#### `LightSdkPlugin.Companion.BLOCKED_IMPORTS` (val)

```kotlin
val BLOCKED_IMPORTS
```

#### `LightSdkPlugin.Companion.BLOCKED_CODE_PATTERNS` (val)

```kotlin
val BLOCKED_CODE_PATTERNS
```

#### `LightSdkPlugin.Companion.UNIVERSAL_BUILD_SCRIPT_PATTERNS` (val)

```kotlin
val UNIVERSAL_BUILD_SCRIPT_PATTERNS
```

 Build-script patterns banned everywhere (SDK modules + consumer apps).

#### `LightSdkPlugin.Companion.CONSUMER_BUILD_SCRIPT_PATTERNS` (val)

```kotlin
val CONSUMER_BUILD_SCRIPT_PATTERNS
```

 Build-script patterns banned only on consumer (tool) modules.

#### `LightSdkPlugin.Companion.findBuildScriptViolations` (fun)

```kotlin
fun findBuildScriptViolations(content: String, isConsumer: Boolean): List<String>
```

Takes the script body and returns one violation message per problem. Used by the Gradle
Plugin entry point and by tests.

#### `LightSdkPlugin.Companion.findSourceLineViolations` (fun)

```kotlin
fun findSourceLineViolations(line: String): List<String>
```

Pure-function form of the per-line source check. Returns one
violation message per problem found in the line.

#### `LightSdkPlugin.Companion.findJavaSourceViolations` (fun)

```kotlin
fun findJavaSourceViolations(srcDir: File, projectDir: File): List<String>
```

Returns one violation message per `.java` file under the given src dir.

## plugin/src/main/kotlin/com/thelightphone/plugin/LightSdkProcessor.kt

Package `com.thelightphone.plugin`

### `LightSdkProcessor` (class)

```kotlin
class LightSdkProcessor(
    private val codeGenerator: CodeGenerator,
    private val logger: KSPLogger,
) : SymbolProcessor
```

### `LightSdkProcessorProvider` (class)

```kotlin
class LightSdkProcessorProvider : SymbolProcessorProvider
```

## plugin/src/main/kotlin/com/thelightphone/plugin/LightToolMetadata.kt

Package `com.thelightphone.plugin`

### `LightToolMetadata` (class)

```kotlin
data class LightToolMetadata(
    val toolId: String,
    val label: String,
    val versionCode: Int,
    val versionName: String,
    val permissions: List<String>,
    val capabilities: List<String> = emptyList(),
    val serverPackage: String,
    val orientation: String? = null,
    val largeHeap: Boolean = false,
)
```

Parsed + validated representation of `lighttool.toml`. Every field has been
checked against the [LightToolPolicy] allowlists; downstream code can pass
these values straight into AGP and the generated manifest without further
sanitisation.

Validation runs at Gradle configure time, so misconfigured tools fail
locally with the same message a dev would get from the build server.

#### `LightToolMetadata.Companion` (object)

```kotlin
companion object
```

#### `LightToolMetadata.Companion.FILE_NAME` (val)

```kotlin
const val FILE_NAME: String
```

#### `LightToolMetadata.Companion.MAX_FILE_BYTES` (val)

```kotlin
const val MAX_FILE_BYTES: Long
```

#### `LightToolMetadata.Companion.parse` (fun)

```kotlin
fun parse(file: File, allowAltServerPackage: Boolean = false): LightToolMetadata
```

 Throws [LightToolMetadataException] if [file] is missing, malformed,
or violates the policy. The exception message is dev-facing.

### `LightToolMetadataException` (class)

```kotlin
class LightToolMetadataException(message: String) : RuntimeException(message)
```

### `LightToolPolicy` (object)

```kotlin
object LightToolPolicy
```

 Policy values lifted into one object so tests and the validator share them.

#### `LightToolPolicy.TOOL_ID_PATTERN` (val)

```kotlin
val TOOL_ID_PATTERN: Regex
```

#### `LightToolPolicy.RESERVED_TOOL_ID_NAMESPACES` (val)

```kotlin
val RESERVED_TOOL_ID_NAMESPACES: Set<String>
```

 Second id segment of Light's own namespaces, under any first segment; the build server rejects them.

#### `LightToolPolicy.isReservedToolId` (fun)

```kotlin
fun isReservedToolId(id: String): Boolean
```

#### `LightToolPolicy.VERSION_NAME_PATTERN` (val)

```kotlin
val VERSION_NAME_PATTERN: Regex
```

#### `LightToolPolicy.TOOL_LABEL_PATTERN` (val)

```kotlin
val TOOL_LABEL_PATTERN: Regex
```

#### `LightToolPolicy.MAX_VERSION_CODE` (val)

```kotlin
const val MAX_VERSION_CODE: Int
```

#### `LightToolPolicy.LIGHTOS_SERVER_PACKAGE` (val)

```kotlin
const val LIGHTOS_SERVER_PACKAGE: String
```

#### `LightToolPolicy.ALLOWED_ORIENTATIONS` (val)

```kotlin
val ALLOWED_ORIENTATIONS: Set<String>
```

#### `LightToolPolicy.LARGE_HEAP` (val)

```kotlin
const val LARGE_HEAP: String
```

#### `LightToolPolicy.ALLOWED_PERMISSIONS` (val)

```kotlin
val ALLOWED_PERMISSIONS: Set<String>
```

#### `LightToolPolicy.DETACHED_AUDIO` (val)

```kotlin
const val DETACHED_AUDIO: String
```

#### `LightToolPolicy.AUDIO_DASH` (val)

```kotlin
const val AUDIO_DASH: String
```

#### `LightToolPolicy.TOOL_MANAGER_PROVIDER` (val)

```kotlin
const val TOOL_MANAGER_PROVIDER: String
```

#### `LightToolPolicy.CLEARTEXT_HTTP` (val)

```kotlin
const val CLEARTEXT_HTTP: String
```

Allows a tool to access resources over plain HTTP, which Android blocks by
default. Useful for tools that need to reach self-hosted servers on the
user's own network.

#### `LightToolPolicy.ALERTS` (val)

```kotlin
const val ALERTS: String
```

 Scheduled alerts that wake the device and bring the tool forward.

#### `LightToolPolicy.ALLOWED_CAPABILITIES` (val)

```kotlin
val ALLOWED_CAPABILITIES: Set<String>
```

#### `LightToolPolicy.MEDIA3_VERSION` (val)

```kotlin
val MEDIA3_VERSION: String
```

 media3 version the SDK is built against, generated from its catalog.

#### `LightToolPolicy.CAPABILITY_IMPLIED_DEPENDENCIES` (val)

```kotlin
val CAPABILITY_IMPLIED_DEPENDENCIES: Map<String, List<String>>
```

 Dependencies a capability puts on the tool's classpath.

#### `LightToolPolicy.CAPABILITY_IMPLIED_PERMISSIONS` (val)

```kotlin
val CAPABILITY_IMPLIED_PERMISSIONS: Map<String, List<String>>
```

Permissions a capability contributes to the generated manifest. These are
deliberately absent from [ALLOWED_PERMISSIONS]: a bare platform permission
says nothing about what the tool asked for (any transitive dependency can
declare one), so the capability owns them instead. POST_NOTIFICATIONS is
the exception: alerts need it, but so does posting a plain notification.

#### `LightToolPolicy.capabilityMarker` (fun)

```kotlin
fun capabilityMarker(capability: String): String
```

Application `<meta-data>` key marking [capability] as declared. Under our
own namespace, so only our generator can produce it — the property a
platform permission cannot have.

#### `LightToolPolicy.META_DATA_TOOL_MANAGER_PROVIDER` (val)

```kotlin
const val META_DATA_TOOL_MANAGER_PROVIDER: String
```

#### `LightToolPolicy.PERMISSION_IMPLIED_FEATURES` (val)

```kotlin
val PERMISSION_IMPLIED_FEATURES: Map<String, List<String>>
```

Permissions that Play Store / lint infer as also requiring a hardware
feature. Lacking a matching `<uses-feature>` element triggers
PermissionImpliesUnsupportedChromeOsHardware (and similar) lint
failures. We auto-emit each implied feature with `required="false"`
because every Light Phone has the hardware, and we don't want Play
Store filters excluding devices we don't actually need to exclude.

#### `LightToolPolicy.PERMISSION_IMPLIED_PERMISSIONS` (val)

```kotlin
val PERMISSION_IMPLIED_PERMISSIONS: Map<String, List<String>>
```

Permissions that pull in another permission's `<uses-permission>` element.
Android/Play Store lint (`CoarseFineLocation`) flags requesting FINE
without also requesting COARSE, so we emit both any time a tool declares
just FINE rather than making every tool remember to list both.

## plugin/src/main/kotlin/com/thelightphone/plugin/ManifestGenerator.kt

Package `com.thelightphone.plugin`

### `ManifestGenerator` (object)

```kotlin
object ManifestGenerator
```

Renders an `AndroidManifest.xml` from validated [LightToolMetadata].

The skeleton mirrors what every Light SDK tool needs (LightSdkApplication +
LightActivity + LightSdkReceiver + SDK-marker query). The only variation
across tools is the label and the set of `<uses-permission>` entries.

All user-controlled strings have already been validated, but we XML-escape
them anyway so a future loosening of the validators can't open a manifest
injection.

#### `ManifestGenerator.render` (fun)

```kotlin
fun render(metadata: LightToolMetadata): String
```

## plugin/src/main/kotlin/com/thelightphone/plugin/ValidateResolvedDependenciesTask.kt

Package `com.thelightphone.plugin`

### `ValidateResolvedDependenciesTask` (class)

```kotlin
abstract class ValidateResolvedDependenciesTask : DefaultTask()
```

Compares what each configuration resolved to against the allowlist,
flagging first-level modules that are neither allowed nor a transitive of
an allowed module. Declared dependencies are checked at configure time, so
this only catches what changed during resolution.

#### `ValidateResolvedDependenciesTask.resolutionRoots` (val)

Annotations: `@get:Internal`

```kotlin
val resolutionRoots
```

#### `ValidateResolvedDependenciesTask.validate` (fun)

Annotations: `@TaskAction`

```kotlin
fun validate()
```
