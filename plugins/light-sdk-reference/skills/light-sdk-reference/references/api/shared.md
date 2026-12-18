# Light SDK API: `shared`

_Generated from `lightphone/light-sdk` @ `f42dc89cbe4b` (2026-12-17), sdkVersion **0.4.7**. Do not edit by hand: rerun `scripts/generate.py`._

Types shared between the client library and LightOS.

## Files

- [sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/LightConstants.kt](#sdksharedsrcmainkotlincomthelightphonesdksharedlightconstantskt) — `LightConstants`
- [sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/LightResult.kt](#sdksharedsrcmainkotlincomthelightphonesdksharedlightresultkt) — `LightResult`, `getOrNull`, `getOrElse`, `error`, `asKotlinResult`
- [sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/LightServerData.kt](#sdksharedsrcmainkotlincomthelightphonesdksharedlightserverdatakt) — `LightServerPushCredentials`, `LightServerData`
- [sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/LightServiceMethod.kt](#sdksharedsrcmainkotlincomthelightphonesdksharedlightservicemethodkt) — `lightJson`, `LightServiceMethod`, `allMethods`
- [sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/ToolFilterLevel.kt](#sdksharedsrcmainkotlincomthelightphonesdksharedtoolfilterlevelkt) — `ToolFilterLevel`

## sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/LightConstants.kt

Package `com.thelightphone.sdk.shared`

### `LightConstants` (object)

```kotlin
object LightConstants
```

#### `LightConstants.ACTION_SDK_MARKER` (val)

```kotlin
const val ACTION_SDK_MARKER
```

#### `LightConstants.SDK_VERSION_KEY` (val)

```kotlin
const val SDK_VERSION_KEY: String
```

#### `LightConstants.PUSH_INSTANCE_REMOTE` (val)

```kotlin
const val PUSH_INSTANCE_REMOTE
```

 UnifiedPush instance IDs for the two channels

#### `LightConstants.PUSH_INSTANCE_LOCAL` (val)

```kotlin
const val PUSH_INSTANCE_LOCAL
```

#### `LightConstants.PUSH_CHANNEL_REMOTE` (val)

```kotlin
const val PUSH_CHANNEL_REMOTE
```

 Message extra sent during registration to signal channel type

#### `LightConstants.PUSH_CHANNEL_LOCAL` (val)

```kotlin
const val PUSH_CHANNEL_LOCAL
```

#### `LightConstants.ACTION_BIND_SDK_SERVICE` (val)

```kotlin
const val ACTION_BIND_SDK_SERVICE
```

 Intent action used to bind to the LightSdkService

#### `LightConstants.TRANSACTION_REQUEST` (val)

```kotlin
const val TRANSACTION_REQUEST
```

 Binder transaction code for client -> server requests

#### `LightConstants.CAPABILITY_ALERTS_MARKER` (val)

```kotlin
const val CAPABILITY_ALERTS_MARKER
```

Application meta-data the Light Gradle plugin writes for tools that declare
`capabilities = ["alerts"]` in lighttool.toml.

#### `LightConstants.EXTRA_ALERT_ID` (val)

```kotlin
const val EXTRA_ALERT_ID
```

Notification extra (the alert id) marking a notification as a scheduled tool alert.
The server foregrounds the posting tool when it sees one.

#### `LightConstants.EXTRA_BRING_FORWARD` (val)

```kotlin
const val EXTRA_BRING_FORWARD
```

 Intent extra telling LightActivity to come forward and hold the screen on for an alert.

#### `LightConstants.LIGHT_ACTIVITY_CLASS` (val)

```kotlin
const val LIGHT_ACTIVITY_CLASS
```

 Every tool's single activity, declared by the Light Gradle plugin's generated manifest.

#### `LightConstants.LIGHT_FILE_PROVIDER_AUTHORITY` (val)

```kotlin
const val LIGHT_FILE_PROVIDER_AUTHORITY
```

## sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/LightResult.kt

Package `com.thelightphone.sdk.shared`

### `LightResult` (interface)

```kotlin
sealed interface LightResult<out T>
```

#### `LightResult.ErrorCode` (class)

```kotlin
enum class ErrorCode
```

#### `LightResult.Success` (class)

```kotlin
data class Success<T>(val data: T) : LightResult<T>
```

#### `LightResult.Error` (class)

```kotlin
data class Error(val code: ErrorCode, val extra: String? = null) : LightResult<Nothing>
```

### `getOrNull` (fun)

```kotlin
fun <T> LightResult<T>.getOrNull()
```

### `getOrElse` (fun)

```kotlin
inline fun <T> LightResult<T>.getOrElse(block: (LightResult.Error) -> T)
```

### `error` (val)

```kotlin
val LightResult<*>.error: LightResult.Error?
```

### `asKotlinResult` (val)

```kotlin
val <T> LightResult<T>.asKotlinResult: Result<T>
```

## sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/LightServerData.kt

Package `com.thelightphone.sdk.shared`

### `LightServerPushCredentials` (class)

```kotlin
data class LightServerPushCredentials(val pushEndpoint: String, val pushRegistrationDate: Instant)
```

### `LightServerData` (class)

```kotlin
data class LightServerData(val pushCredentials: LightServerPushCredentials?)
```

## sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/LightServiceMethod.kt

Package `com.thelightphone.sdk.shared`

### `lightJson` (val)

```kotlin
val lightJson
```

### `LightServiceMethod` (interface)

```kotlin
sealed interface LightServiceMethod<TRequest, TResponse>
```

Defines a typed method that a client can call on the server's bound service.

#### `LightServiceMethod.id` (val)

```kotlin
val id: String
```

#### `LightServiceMethod.requestSerializer` (val)

```kotlin
val requestSerializer: KSerializer<TRequest>
```

#### `LightServiceMethod.responseSerializer` (val)

```kotlin
val responseSerializer: KSerializer<TResponse>
```

#### `LightServiceMethod.encodeRequest` (fun)

```kotlin
fun encodeRequest(request: TRequest): String
```

#### `LightServiceMethod.decodeRequest` (fun)

```kotlin
fun decodeRequest(json: String): TRequest
```

#### `LightServiceMethod.encodeResponse` (fun)

```kotlin
fun encodeResponse(response: TResponse): String
```

#### `LightServiceMethod.decodeResponse` (fun)

```kotlin
fun decodeResponse(json: String): TResponse
```

#### `LightServiceMethod.GetToken` (object)

```kotlin
object GetToken : LightServiceMethod<Unit, GetToken.Response>
```

Define all service methods below. DO NOT CHANGE EXISTING METHODS

#### `LightServiceMethod.GetToken.Response` (class)

Annotations: `@Serializable`

```kotlin
data class Response(val token: String)
```

#### `LightServiceMethod.GetVersion` (object)

```kotlin
object GetVersion : LightServiceMethod<Unit, GetVersion.Response>
```

#### `LightServiceMethod.GetVersion.Response` (class)

Annotations: `@Serializable`

```kotlin
data class Response(val version: String)
```

#### `LightServiceMethod.SetRingtone` (object)

```kotlin
object SetRingtone : LightServiceMethod<Request, Unit>
```

#### `LightServiceMethod.SetRingtone.Request` (class)

Annotations: `@Serializable`

```kotlin
data class Request(val type: Int, val uri: String)
```

#### `LightServiceMethod.GetKeyboardOptions` (object)

```kotlin
object GetKeyboardOptions : LightServiceMethod<Unit, GetKeyboardOptions.Response>
```

#### `LightServiceMethod.GetKeyboardOptions.Response` (class)

Annotations: `@Serializable`

```kotlin
data class Response(
    // "😅😅😅😅😅😅" -> keyboard will parse out emoji code points
    val emojisAsString: String?,
    val displayVoice: Boolean,
    val enableKeyAnimation: Boolean,
    // optional for older sdk servers that omit this field
    val swipeEnabled: Boolean? = null,
)
```

#### `LightServiceMethod.GetUserPreferences` (object)

```kotlin
object GetUserPreferences : LightServiceMethod<Unit, GetUserPreferences.Response>
```

#### `LightServiceMethod.GetUserPreferences.Response` (class)

Annotations: `@Serializable`

```kotlin
data class Response(
    val hapticsEnabled: Boolean,
)
```

#### `LightServiceMethod.GetPermission` (object)

```kotlin
object GetPermission : LightServiceMethod<GetPermission.Request, GetPermission.Response>
```

#### `LightServiceMethod.GetPermission.Result` (class)

```kotlin
enum class Result
```

#### `LightServiceMethod.GetPermission.Request` (class)

Annotations: `@Serializable`

```kotlin
data class Request(val permissionName: String)
```

#### `LightServiceMethod.GetPermission.Response` (class)

Annotations: `@Serializable`

```kotlin
data class Response(
    val permissionResult: Result
)
```

#### `LightServiceMethod.RequestPermissionComponent` (object)

```kotlin
object RequestPermissionComponent : LightServiceMethod<Unit, RequestPermissionComponent.Response>
```

#### `LightServiceMethod.RequestPermissionComponent.PERMISSION_NAME_KEY` (val)

```kotlin
const val PERMISSION_NAME_KEY
```

#### `LightServiceMethod.RequestPermissionComponent.Response` (class)

Annotations: `@Serializable`

```kotlin
data class Response(val componentName: String)
```

#### `LightServiceMethod.DeviceKeyEvent` (object)

```kotlin
object DeviceKeyEvent : LightServiceMethod<DeviceKeyEvent.Request, Unit>
```

#### `LightServiceMethod.DeviceKeyEvent.Request` (class)

Annotations: `@Serializable`

```kotlin
data class Request(
    val keyCode: Int,
    val repeatCount: Int?,
    val action: Int, // Android KeyEvent actions
    val characters: String?,
    val unicodeChar: Int,
    // if this key event will trigger the server to take over the screen
    // optionally pass the flattened component to re-launch when it is done
    val componentToRelaunch: String?,
)
```

#### `LightServiceMethod.OpenDialer` (object)

```kotlin
object OpenDialer : LightServiceMethod<OpenDialer.Request, Unit>
```

#### `LightServiceMethod.OpenDialer.Request` (class)

Annotations: `@Serializable`

```kotlin
data class Request(
    val phoneNumber: String,
)
```

#### `LightServiceMethod.OpenBluetoothSettings` (object)

```kotlin
object OpenBluetoothSettings : LightServiceMethod<Unit, Unit>
```

#### `LightServiceMethod.GetCurrentLocation` (object)

```kotlin
object GetCurrentLocation : LightServiceMethod<Unit, GetCurrentLocation.Response>
```

#### `LightServiceMethod.GetCurrentLocation.Response` (class)

Annotations: `@Serializable`

```kotlin
data class Response(
    val latitude: Double? = null,
    val longitude: Double? = null,
    val accuracyMeters: Double? = null,
    val timestampMs: Long? = null,
)
```

#### `LightServiceMethod.GetDefaultLocation` (object)

```kotlin
object GetDefaultLocation : LightServiceMethod<Unit, GetDefaultLocation.Response>
```

#### `LightServiceMethod.GetDefaultLocation.Response` (class)

Annotations: `@Serializable`

```kotlin
data class Response(
    val latitude: Double? = null,
    val longitude: Double? = null,
)
```

#### `LightServiceMethod.RequestLocationUpdates` (object)

```kotlin
object RequestLocationUpdates : LightServiceMethod<Unit, Unit>
```

#### `LightServiceMethod.ReleaseLocationUpdates` (object)

```kotlin
object ReleaseLocationUpdates : LightServiceMethod<Unit, Unit>
```

#### `LightServiceMethod.GetKeyboardPackage` (object)

```kotlin
object GetKeyboardPackage : LightServiceMethod<Unit, GetKeyboardPackage.Response>
```

#### `LightServiceMethod.GetKeyboardPackage.Response` (class)

Annotations: `@Serializable`

```kotlin
data class Response(
    val packageName: String? = null,
)
```

#### `LightServiceMethod.CustomServiceMethod` (class)

```kotlin
abstract class CustomServiceMethod<Req, Res> : LightServiceMethod<Req, Res>
```

Base type for tool-defined methods that are not part of [allMethods].
The server routes these through [com.thelightphone.sdk.server.LightSdkServer.customServiceMethodResolver].

### `allMethods` (val)

```kotlin
val allMethods: Map<String, LightServiceMethod<*, *>>
```

## sdk/shared/src/main/kotlin/com/thelightphone/sdk/shared/ToolFilterLevel.kt

Package `com.thelightphone.sdk.shared`

### `ToolFilterLevel` (class)

```kotlin
enum class ToolFilterLevel
```

Which APKs LightOS admits for installation or update, from strictest to most permissive.
Tightening this setting does not revoke a matching admission for an installed APK.

Persisted two ways, so neither may change for an existing constant: hosts store the level by
ordinal (settings, the LightOS JS bridge), and admission records store it by name. Append new
levels only at the end.
