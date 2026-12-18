# Light SDK API: `client`

_Generated from `lightphone/light-sdk` @ `f42dc89cbe4b` (2026-12-17), sdkVersion **0.4.7**. Do not edit by hand: rerun `scripts/generate.py`._

Tool-facing framework: LightScreen, view models, jobs, permissions, storage, networking primitives.

## Files

- [sdk/client/src/main/kotlin/com/thelightphone/sdk/EntryPoint.kt](#sdkclientsrcmainkotlincomthelightphonesdkentrypointkt) — `EntryPoint`, `LightEntryPoint`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/InitialScreen.kt](#sdkclientsrcmainkotlincomthelightphonesdkinitialscreenkt) — `InitialScreen`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightActivity.kt](#sdkclientsrcmainkotlincomthelightphonesdklightactivitykt) — `LightActivity`, `SealedLightContext`, `SealedLightActivity`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightAlertReceiver.kt](#sdkclientsrcmainkotlincomthelightphonesdklightalertreceiverkt) — `LightAlert`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightClientUiUtils.kt](#sdkclientsrcmainkotlincomthelightphonesdklightclientuiutilskt) — `LightQrCodeScanner`, `rememberLightNfc`, `LightNfcTapReader`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightConnectivity.kt](#sdkclientsrcmainkotlincomthelightphonesdklightconnectivitykt) — `NetworkStatus`, `LightConnectivity`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightContacts.kt](#sdkclientsrcmainkotlincomthelightphonesdklightcontactskt) — `LightContacts`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightDb.kt](#sdkclientsrcmainkotlincomthelightphonesdklightdbkt) — `buildDatabase`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightFileShare.kt](#sdkclientsrcmainkotlincomthelightphonesdklightfilesharekt) — `LightFileShare`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightHapticsManager.kt](#sdkclientsrcmainkotlincomthelightphonesdklighthapticsmanagerkt) — `refreshHapticsEnabled`, `rememberHapticsEnabled`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightKeyboardManager.kt](#sdkclientsrcmainkotlincomthelightphonesdklightkeyboardmanagerkt) — `refreshKeyboardOptions`, `rememberKeyboardOptions`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightMedia.kt](#sdkclientsrcmainkotlincomthelightphonesdklightmediakt) — `LightMedia`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightNotifications.kt](#sdkclientsrcmainkotlincomthelightphonesdklightnotificationskt) — `LightNotifications`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightPushManager.kt](#sdkclientsrcmainkotlincomthelightphonesdklightpushmanagerkt) — `LightPushManager`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightPushService.kt](#sdkclientsrcmainkotlincomthelightphonesdklightpushservicekt) — `LightPushService`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightScreen.kt](#sdkclientsrcmainkotlincomthelightphonesdklightscreenkt) — `SimpleLightScreen`, `LightScreen`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightSdkApplication.kt](#sdkclientsrcmainkotlincomthelightphonesdklightsdkapplicationkt) — `LightSdkApplication`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightSdkReceiver.kt](#sdkclientsrcmainkotlincomthelightphonesdklightsdkreceiverkt) — `LightSdkReceiver`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightServiceConnection.kt](#sdkclientsrcmainkotlincomthelightphonesdklightserviceconnectionkt) — `callRemoteServiceMethod`, `checkPermission`, `PermissionRequestLauncher`, `rememberPermissionRequestLauncher`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightSettings.kt](#sdkclientsrcmainkotlincomthelightphonesdklightsettingskt) — `openBluetoothSettings`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightToolManagerJobBridge.kt](#sdkclientsrcmainkotlincomthelightphonesdklighttoolmanagerjobbridgekt) — `LightToolManagerJobBridge`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightToolManagerNotifyJob.kt](#sdkclientsrcmainkotlincomthelightphonesdklighttoolmanagernotifyjobkt) — `LightToolManagerNotifyJob`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightViewModel.kt](#sdkclientsrcmainkotlincomthelightphonesdklightviewmodelkt) — `LightViewModel`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/LightWork.kt](#sdkclientsrcmainkotlincomthelightphonesdklightworkkt) — `LightJob`, `LIGHT_FAIL_REASON`, `LIGHT_SUCCESS_MESSAGE`, `LIGHT_SUCCESS_OUTPUT_FILE`, `LightJobResult`, `LightJobHandler`, `LightJobState`, `LightWork`, `LightJobWorkManagerWrapper`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/AudioExceptions.kt](#sdkclientsrcmainkotlincomthelightphonesdkaudioaudioexceptionskt) — `LightAudioException`, `LightAudioRecorderException`, `LightAudioCaptureException`, `LightAudioPlayerException`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/AudioTypes.kt](#sdkclientsrcmainkotlincomthelightphonesdkaudioaudiotypeskt) — `LightAudioUsage`, `LightAudioPlayback`, `LightPlaybackState`, `LightRepeatMode`, `LightAudioErrorKind`, `LightAudioError`, `RecorderConfig`, `MicSource`, `CaptureConfig`, `AudioCapabilities`, `LightMediaMetadata`, `LightStreamMetadata`, `LightAudioSource`, `LightStreamDisplay`, `LightAudioItem`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudio.kt](#sdkclientsrcmainkotlincomthelightphonesdkaudiolightaudiokt) — `LightPlayerSpec`, `LightAudio`, `DefaultLightAudio`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudioCapture.kt](#sdkclientsrcmainkotlincomthelightphonesdkaudiolightaudiocapturekt) — `LightAudioCapture`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudioPlayer.kt](#sdkclientsrcmainkotlincomthelightphonesdkaudiolightaudioplayerkt) — `LightAudioPlayerAvailability`, `LightAudioPlayer`, `LightQueueItem`, `NO_MEDIA_ITEM`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudioRecorder.kt](#sdkclientsrcmainkotlincomthelightphonesdkaudiolightaudiorecorderkt) — `LightAudioRecorder`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudioVoice.kt](#sdkclientsrcmainkotlincomthelightphonesdkaudiolightaudiovoicekt) — `LightAudioVoice`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightMediaCache.kt](#sdkclientsrcmainkotlincomthelightphonesdkaudiolightmediacachekt) — `LightMediaCache`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/LightIsoDep.kt](#sdkclientsrcmainkotlincomthelightphonesdknfclightisodepkt) — `LightIsoDep`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/LightNfc.kt](#sdkclientsrcmainkotlincomthelightphonesdknfclightnfckt) — `LightNfc`, `DefaultLightNfc`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/LightNfcReader.kt](#sdkclientsrcmainkotlincomthelightphonesdknfclightnfcreaderkt) — `LightNfcReader`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/LightNfcTypes.kt](#sdkclientsrcmainkotlincomthelightphonesdknfclightnfctypeskt) — `LightNfcAvailability`, `LightNfcTechnology`, `LightNfcReaderConfig`, `LightNfcRecord`, `LightNfcTap`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/NfcExceptions.kt](#sdkclientsrcmainkotlincomthelightphonesdknfcnfcexceptionskt) — `LightNfcException`, `LightNfcUnavailableException`, `LightNfcReadException`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/textentry/LightEditText.kt](#sdkclientsrcmainkotlincomthelightphonesdktextentrylightedittextkt) — `LightTextEditResult`
- [sdk/client/src/main/kotlin/com/thelightphone/sdk/textentry/LightTextEntry.kt](#sdkclientsrcmainkotlincomthelightphonesdktextentrylighttextentrykt) — `LightTextEntry`

## sdk/client/src/main/kotlin/com/thelightphone/sdk/EntryPoint.kt

Package `com.thelightphone.sdk`

### `EntryPoint` (class)

Annotations: `@Keep`, `@Target(AnnotationTarget.CLASS)`, `@Retention(AnnotationRetention.RUNTIME)`

```kotlin
annotation class EntryPoint
```

### `LightEntryPoint` (interface)

```kotlin
interface LightEntryPoint
```

#### `LightEntryPoint.onToolCreate` (fun)

```kotlin
suspend fun onToolCreate(serverData: StateFlow<LightServerData?>): Unit
```

#### `LightEntryPoint.onPushNotification` (fun)

```kotlin
suspend fun onPushNotification(data: ByteArray): Unit
```

#### `LightEntryPoint.onAlert` (fun)

```kotlin
suspend fun onAlert(alert: LightAlert): Boolean
```

Called when an alert scheduled with [LightNotifications.schedule] arrives, after the SDK
has brought the tool forward. Call [LightAlert.dismiss] once the user has dealt with it;
until then LightOS brings the tool back each time the screen turns off. Return true to drop
the alert, or false to keep it so a reboot delivers it again until
[LightNotifications.cancel] drops it.

#### `LightEntryPoint.getToolManagerManifest` (fun)

```kotlin
fun getToolManagerManifest(): ClientToolManifest?
```

#### `LightEntryPoint.onToolManagerDataUpdate` (fun)

```kotlin
suspend fun onToolManagerDataUpdate(): Unit
```

#### `LightEntryPoint.enablePushNotifications` (val)

```kotlin
val enablePushNotifications: Boolean
```

#### `LightEntryPoint.enableRecentsScreenshots` (val)

```kotlin
val enableRecentsScreenshots: Boolean
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/InitialScreen.kt

Package `com.thelightphone.sdk`

### `InitialScreen` (class)

Annotations: `@Keep`, `@Target(AnnotationTarget.CLASS)`, `@Retention(AnnotationRetention.RUNTIME)`

```kotlin
annotation class InitialScreen
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightActivity.kt

Package `com.thelightphone.sdk`

### `LightActivity` (class)

```kotlin
class LightActivity internal constructor() : ComponentActivity()
```

### `SealedLightContext` (class)

```kotlin
class SealedLightContext(internal val androidContext: Context)
```

#### `SealedLightContext.dataStore` (val)

```kotlin
val dataStore: DataStore<Preferences> by lazy
```

#### `SealedLightContext.filesDir` (val)

```kotlin
val filesDir: File by lazy
```

#### `SealedLightContext.fileShare` (val)

```kotlin
val fileShare: LightFileShare by lazy
```

#### `SealedLightContext.notifications` (val)

```kotlin
val notifications: LightNotifications by lazy
```

#### `SealedLightContext.media` (val)

```kotlin
val media: LightMedia by lazy
```

#### `SealedLightContext.contacts` (val)

```kotlin
val contacts: LightContacts by lazy
```

#### `SealedLightContext.connectivity` (val)

```kotlin
val connectivity: LightConnectivity by lazy
```

#### `SealedLightContext.textEntry` (val)

```kotlin
val textEntry: LightTextEntry by lazy
```

#### `SealedLightContext.readAsset` (fun)

```kotlin
fun readAsset(path: String): ByteArray
```

### `SealedLightActivity` (class)

```kotlin
class SealedLightActivity(internal val activity: LightActivity)
```

Wrapper class to pass around an instance of LightActivity without exposing it to
user code. Sorry! :)

#### `SealedLightActivity.vibrator` (val)

```kotlin
val vibrator: LightVibrator by lazy
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightAlertReceiver.kt

Package `com.thelightphone.sdk`

### `LightAlert` (class)

```kotlin
class LightAlert internal constructor(
    val id: String,
    val title: String,
    val text: String,
    private val context: Context,
)
```

 An alert that has arrived. Call [dismiss] once the user has dealt with it.

#### `LightAlert.dismiss` (fun)

```kotlin
fun dismiss()
```

Ends the alert: clears its notification, so LightOS stops bringing the tool back each time
the screen turns off. Until then the tool is what the user sees whenever the screen turns on.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightClientUiUtils.kt

Package `com.thelightphone.sdk`

### `LightQrCodeScanner` (fun)

Annotations: `@Composable`

```kotlin
fun LightQrCodeScanner(
    onScanned: (String) -> Unit,
    onBack: () -> Unit,
    modifier: Modifier = Modifier,
    title: String = "Scan QR Code",
    formats: List<Int> = LightBarcodeFormats.QR_ONLY,
    onScannedBarcode: ((LightScannedBarcode) -> Unit)? = null,
)
```

QR-specific wrapper around the UI library's [LightCodeScanner] that includes
the client library's functions for checking and requesting the camera
permission for the SDK server.

Defaults to QR-only. Pass [LightBarcodeFormats] constants in [formats] to
decode other symbologies, and [onScannedBarcode] to receive the full result
(format + raw payload bytes) for every scan instead of the QR-filtered
plain string.

### `rememberLightNfc` (fun)

Annotations: `@Composable`

```kotlin
fun rememberLightNfc(): LightNfc?
```

### `LightNfcTapReader` (fun)

Annotations: `@Composable`

```kotlin
fun LightNfcTapReader(
    onTap: (LightNfcTap) -> Unit,
    onBack: () -> Unit,
    modifier: Modifier = Modifier,
    title: String = "Tap",
    prompt: String = "Hold your phone near the other device.",
)
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightConnectivity.kt

Package `com.thelightphone.sdk`

### `NetworkStatus` (class)

```kotlin
data class NetworkStatus(
    val isConnected: Boolean,
    val isWifi: Boolean,
    val isMetered: Boolean
)
```

### `LightConnectivity` (class)

```kotlin
class LightConnectivity(androidContext: Context)
```

#### `LightConnectivity.currentStatus` (val)

```kotlin
val currentStatus: NetworkStatus
```

#### `LightConnectivity.observeNetworkStatus` (fun)

Annotations: `@RequiresPermission(Manifest.permission.ACCESS_NETWORK_STATE)`

```kotlin
fun observeNetworkStatus(): Flow<NetworkStatus>
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightContacts.kt

Package `com.thelightphone.sdk`

### `LightContacts` (class)

```kotlin
class LightContacts internal constructor(
    private val context: Context,
    private val ioDispatcher: CoroutineDispatcher = Dispatchers.IO
)
```

#### `LightContacts.Contact` (class)

```kotlin
data class Contact(
    val id: Long,
    val name: String,
)
```

#### `LightContacts.Directory` (class)

```kotlin
data class Directory(
    val contacts: List<Contact>,
    val truncated: Boolean,
)
```

#### `LightContacts.LabeledValue` (class)

```kotlin
data class LabeledValue(
    val label: String,
    val value: String,
)
```

#### `LightContacts.Details` (class)

```kotlin
data class Details(
    val id: Long,
    val name: String,
    val phones: List<LabeledValue>,
    val emails: List<LabeledValue>,
    val addresses: List<LabeledValue>,
    val websites: List<LabeledValue>,
    val events: List<LabeledValue>,
    val organization: String?,
    val note: String?,
)
```

#### `LightContacts.load` (fun)

```kotlin
suspend fun load(limit: Int = MAX_LISTED): Directory
```

load contacts using standard Android ContentResolver

will return a [Directory] with a maximum of [limit] entries
passing a negative [limit] will return all possible contacts

runs on [Dispatchers.IO] by default

#### `LightContacts.loadDetails` (fun)

```kotlin
suspend fun loadDetails(id: Long): Details?
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightDb.kt

Package `com.thelightphone.sdk`

### `buildDatabase` (fun)

```kotlin
fun <T : RoomDatabase> SealedLightContext.buildDatabase(
    dbClass: Class<T>,
    dbName: String?,
    configure: RoomDatabase.Builder<T>.() -> RoomDatabase.Builder<T> = { this },
): T
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightFileShare.kt

Package `com.thelightphone.sdk`

### `LightFileShare` (class)

```kotlin
class LightFileShare internal constructor(private val androidContext: Context)
```

Tools for managing files in a "shared" directory that LightOS can access via a content provider

#### `LightFileShare.LightFile` (class)

```kotlin
data class LightFile(
    val name: String,
    val lastModified: Instant,
    val isFile: Boolean
)
```

#### `LightFileShare.read` (fun)

```kotlin
fun <T> read(
    relativePath: String,
    charset: Charset = Charsets.UTF_8,
    block: (InputStreamReader) -> T
): T?
```

#### `LightFileShare.delete` (fun)

```kotlin
fun delete(relativePath: String): Boolean
```

#### `LightFileShare.exists` (fun)

```kotlin
fun exists(relativePath: String): Boolean
```

#### `LightFileShare.list` (fun)

```kotlin
fun list(relativePath: String = ""): List<LightFile>
```

#### `LightFileShare.getUri` (fun)

```kotlin
fun getUri(relativePath: String): Uri
```

#### `LightFileShare.write` (fun)

```kotlin
fun write(relativePath: String, block: (OutputStreamWriter) -> Unit)
```

#### `LightFileShare.readStream` (fun)

```kotlin
fun <T> readStream(relativePath: String, block: (InputStream) -> T): T?
```

#### `LightFileShare.writeBytes` (fun)

```kotlin
fun writeBytes(relativePath: String, bytes: ByteArray)
```

#### `LightFileShare.writeStream` (fun)

```kotlin
fun writeStream(relativePath: String, block: (OutputStream) -> Unit)
```

Writes raw bytes to the file by streaming them through [block], replacing any existing
content. Use this (rather than [write]) for binary data.

The data is written to a temporary file first and only moved into place once [block]
returns, so a reader (such as a backup) never sees a half-written file, and a failure
partway through leaves any existing file untouched.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightHapticsManager.kt

Package `com.thelightphone.sdk`

### `refreshHapticsEnabled` (fun)

```kotlin
suspend fun refreshHapticsEnabled(): Boolean?
```

### `rememberHapticsEnabled` (fun)

Annotations: `@Composable`

```kotlin
fun rememberHapticsEnabled(
    initialValue: Boolean = cachedHapticsEnabled
): StateFlow<Boolean>
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightKeyboardManager.kt

Package `com.thelightphone.sdk`

### `refreshKeyboardOptions` (fun)

```kotlin
suspend fun refreshKeyboardOptions(): KeyboardOptions?
```

### `rememberKeyboardOptions` (fun)

Annotations: `@Composable`

```kotlin
fun rememberKeyboardOptions(
    initialOptions: KeyboardOptions = cachedOptions,
    // temporarily force opt-in for dictation key.
    // We don't support it in LP3 keyboard as of 0.0.19
    allowDictationKey: Boolean = false
): StateFlow<KeyboardOptions>
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightMedia.kt

Package `com.thelightphone.sdk`

### `LightMedia` (class)

```kotlin
class LightMedia internal constructor(private val androidContext: Context)
```

#### `LightMedia.Item` (interface)

```kotlin
sealed interface Item
```

#### `LightMedia.Item.id` (val)

```kotlin
val id: Long
```

#### `LightMedia.Item.name` (val)

```kotlin
val name: String
```

#### `LightMedia.Item.sizeBytes` (val)

```kotlin
val sizeBytes: Long
```

#### `LightMedia.Item.Image` (class)

```kotlin
data class Image(
    override val id: Long,
    override val name: String,
    override val sizeBytes: Long,
) : Item
```

#### `LightMedia.Item.Video` (class)

```kotlin
data class Video(
    override val id: Long,
    override val name: String,
    override val sizeBytes: Long,
) : Item
```

#### `LightMedia.Library` (class)

```kotlin
data class Library<out T : Item>(
    val items: List<T>,
    val truncated: Boolean,
)
```

#### `LightMedia.loadImages` (fun)

```kotlin
fun loadImages(limit: Int = MAX_LISTED): Library<Item.Image>
```

#### `LightMedia.loadVideos` (fun)

```kotlin
fun loadVideos(limit: Int = MAX_LISTED): Library<Item.Video>
```

#### `LightMedia.decodeImage` (fun)

```kotlin
suspend fun decodeImage(item: Item.Image): ImageBitmap?
```

#### `LightMedia.readItem` (fun)

```kotlin
suspend fun <R> readItem(item: Item, block: suspend (InputStream) -> R): R?
```

opens video or image [item] and passes the raw bytes to [block]

#### `LightMedia.Video` (fun)

Annotations: `@Composable`

```kotlin
fun Video(
    item: Item.Video,
    modifier: Modifier = Modifier,
    scale: ContentScale = ContentScale.Fit,
)
```

plays video [item] inside [modifier]. [scale] controls how the picture fills that
frame, the same way [ContentScale] does for an [androidx.compose.foundation.Image].

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightNotifications.kt

Package `com.thelightphone.sdk`

### `LightNotifications` (class)

```kotlin
class LightNotifications(private val context: Context)
```

#### `LightNotifications.canScheduleExactAlerts` (fun)

```kotlin
fun canScheduleExactAlerts(): Boolean
```

#### `LightNotifications.canPostNotifications` (fun)

```kotlin
fun canPostNotifications(): Boolean
```

#### `LightNotifications.post` (fun)

Annotations: `@RequiresPermission(Manifest.permission.POST_NOTIFICATIONS)`

```kotlin
fun post(title: String, text: String)
```

#### `LightNotifications.cancel` (fun)

```kotlin
fun cancel()
```

#### `LightNotifications.schedule` (fun)

```kotlin
fun schedule(id: String, triggerAtMillis: Long, title: String, text: String)
```

Brings the tool forward with [title] and [text] when [triggerAtMillis] arrives, then calls
[LightEntryPoint.onAlert]. The same [id] replaces an alert that was already scheduled.
A time that has already passed is delivered immediately. The alert stays scheduled until
[cancel]. Requires `capabilities = ["alerts"]` in `lighttool.toml`.

#### `LightNotifications.scheduledAlertIds` (val)

```kotlin
val scheduledAlertIds: StateFlow<Set<String>>
```

Ids of the alerts that are scheduled and not yet dropped. An alert leaves the set when
[cancel] drops it, or when it is delivered and [LightEntryPoint.onAlert] returns true.

#### `LightNotifications.cancel` (fun)

```kotlin
fun cancel(id: String)
```

Drops an alert so it does not fire, and so a reboot does not deliver it again. If the alert
is already showing, this also dismisses it, like [LightAlert.dismiss].

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightPushManager.kt

Package `com.thelightphone.sdk`

### `LightPushManager` (class)

```kotlin
class LightPushManager(private val context: Context)
```

#### `LightPushManager.pushCredentialsFlow` (val)

```kotlin
val pushCredentialsFlow
```

#### `LightPushManager.updatePushCredentials` (fun)

```kotlin
suspend fun updatePushCredentials(pushEndpoint: PushEndpoint)
```

#### `LightPushManager.clearPushCredentials` (fun)

```kotlin
suspend fun clearPushCredentials()
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightPushService.kt

Package `com.thelightphone.sdk`

### `LightPushService` (class)

```kotlin
class LightPushService : PushService()
```

#### `LightPushService.Companion` (object)

```kotlin
companion object
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightScreen.kt

Package `com.thelightphone.sdk`

### `SimpleLightScreen` (class)

```kotlin
abstract class SimpleLightScreen<ResultType>(sealedActivity: SealedLightActivity) :
```

### `LightScreen` (class)

```kotlin
abstract class LightScreen<ResultType, VM : LightViewModel<ResultType>>(
    sealedActivity: SealedLightActivity
) : SimpleLightScreen<ResultType>(sealedActivity), ViewModelStoreOwner
```

#### `LightScreen.viewModelClass` (val)

```kotlin
abstract val viewModelClass: Class<VM>
```

#### `LightScreen.createViewModel` (fun)

```kotlin
abstract fun createViewModel(): VM
```

#### `LightScreen.viewModel` (val)

Annotations: `@Suppress("")`

```kotlin
val viewModel: VM by lazy
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightSdkApplication.kt

Package `com.thelightphone.sdk`

### `LightSdkApplication` (class)

```kotlin
open class LightSdkApplication : Application()
```

#### `LightSdkApplication.Companion` (object)

```kotlin
companion object
```

#### `LightSdkApplication.Companion.lightOsData` (val)

```kotlin
val lightOsData: StateFlow<LightServerData>
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightSdkReceiver.kt

Package `com.thelightphone.sdk`

### `LightSdkReceiver` (class)

```kotlin
class LightSdkReceiver : BroadcastReceiver()
```

Marker receiver used by LightOS to discover installed SDK tools.
The intent filter and metadata are declared in the tool's AndroidManifest.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightServiceConnection.kt

Package `com.thelightphone.sdk`

### `callRemoteServiceMethod` (fun)

```kotlin
suspend fun <TRequest, TResponse> callRemoteServiceMethod(
    method: LightServiceMethod<TRequest, TResponse>,
    body: TRequest,
    timeout: Duration = 5.seconds
): LightResult<TResponse>
```

### `checkPermission` (fun)

```kotlin
suspend fun checkPermission(permission: String): LightResult<LightServiceMethod.GetPermission.Response>
```

### `PermissionRequestLauncher` (class)

```kotlin
class PermissionRequestLauncher internal constructor(
    private val activity: Activity,
    private val scope: CoroutineScope,
    private val permission: String
)
```

#### `PermissionRequestLauncher.launch` (fun)

```kotlin
fun launch()
```

### `rememberPermissionRequestLauncher` (fun)

Annotations: `@Composable`

```kotlin
fun rememberPermissionRequestLauncher(
    permission: String,
): PermissionRequestLauncher?
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightSettings.kt

Package `com.thelightphone.sdk`

### `openBluetoothSettings` (fun)

```kotlin
suspend fun openBluetoothSettings(): LightResult<Unit>
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightToolManagerJobBridge.kt

Package `com.thelightphone.sdk`

### `LightToolManagerJobBridge` (class)

```kotlin
class LightToolManagerJobBridge(
    private val sealedContext: SealedLightContext
) : LightFileProviderJobs
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightToolManagerNotifyJob.kt

Package `com.thelightphone.sdk`

### `LightToolManagerNotifyJob` (class)

```kotlin
class LightToolManagerNotifyJob(context: Context, workerParams: WorkerParameters) :
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightViewModel.kt

Package `com.thelightphone.sdk`

### `LightViewModel` (class)

```kotlin
abstract class LightViewModel<T> : ViewModel(), LightKeyHandler
```

#### `LightViewModel.onScreenShow` (fun)

```kotlin
open fun onScreenShow(screen: SimpleLightScreen<T>)
```

#### `LightViewModel.onScreenHide` (fun)

```kotlin
open fun onScreenHide(screen: SimpleLightScreen<T>)
```

#### `LightViewModel.onAppPause` (fun)

```kotlin
open fun onAppPause()
```

#### `LightViewModel.onBackPressed` (fun)

```kotlin
open fun onBackPressed(): Boolean
```

returns false if the ViewModel does not consume the back button event

## sdk/client/src/main/kotlin/com/thelightphone/sdk/LightWork.kt

Package `com.thelightphone.sdk`

### `LightJob` (class)

Annotations: `@Target(AnnotationTarget.PROPERTY)`, `@Retention(AnnotationRetention.SOURCE)`

```kotlin
annotation class LightJob(val key: String)
```

Marks a top-level `val` of type [LightJobHandler] as a background job, registered
under [key] for the rest of the app.

Pass the same [key] string to [LightWork.enqueue], [LightWork.enqueuePeriodic], or
[LightWork.cancel] to schedule or cancel the job. Keys must be non-empty and unique
across the app.

Example:
```
@LightJob("sync-contacts")
val syncContacts: LightJobHandler = { ctx, input ->
    // …do work…
    LightJobResult.Success()
}

// elsewhere:
LightWork.enqueue(lightContext, "sync-contacts")
```

@property key the stable identifier used to look up this job at enqueue time.

### `LIGHT_FAIL_REASON` (val)

```kotlin
const val LIGHT_FAIL_REASON
```

### `LIGHT_SUCCESS_MESSAGE` (val)

```kotlin
const val LIGHT_SUCCESS_MESSAGE
```

### `LIGHT_SUCCESS_OUTPUT_FILE` (val)

```kotlin
const val LIGHT_SUCCESS_OUTPUT_FILE
```

### `LightJobResult` (interface)

```kotlin
sealed interface LightJobResult
```

#### `LightJobResult.Success` (class)

```kotlin
class Success(val outputData: Map<String, String> = emptyMap(), val outputFilePath: String?, val message: String?) : LightJobResult
```

 Job finished successfully.

#### `LightJobResult.Retry` (object)

```kotlin
object Retry : LightJobResult
```

 Job hit a transient failure. Will automatically reschedule with backoff.

#### `LightJobResult.Error` (class)

```kotlin
class Error(val reason: String, val outputData: Map<String, String> = emptyMap()) : LightJobResult
```

 Job has failed permanently.

### `LightJobHandler` (typealias)

```kotlin
typealias LightJobHandler
```

### `LightJobState` (interface)

```kotlin
sealed interface LightJobState
```

Current state of a scheduled [LightJob] instance.

Use [LightWork.observe] to watch state changes over time, or [LightWork.getState] for
a one-shot read. [Succeeded], [Failed], and [Cancelled] are terminal for a one-time
job; periodic jobs cycle from [Succeeded]/[Failed] back through [Enqueued] each interval.

#### `LightJobState.Enqueued` (object)

```kotlin
object Enqueued : LightJobState
```

 Scheduled and waiting to run (or chained behind another job).

#### `LightJobState.Running` (object)

```kotlin
object Running : LightJobState
```

 Currently executing on a WorkManager thread.

#### `LightJobState.Succeeded` (class)

```kotlin
class Succeeded(val outputData: Map<String, String>) : LightJobState
```

 Finished successfully. [outputData] is whatever the handler returned via [LightJobResult.Success].

#### `LightJobState.Failed` (class)

```kotlin
class Failed(val outputData: Map<String, String>) : LightJobState
```

 Finished with a [LightJobResult.Error] or exhausted retries.

#### `LightJobState.Cancelled` (object)

```kotlin
object Cancelled : LightJobState
```

 Cancelled before completion via [LightWork.cancel] or by being replaced.

#### `LightJobState.NotScheduled` (object)

```kotlin
object NotScheduled : LightJobState
```

 No work is currently registered for the requested key/tag.

### `LightWork` (object)

```kotlin
object LightWork
```

#### `LightWork.enqueue` (fun)

```kotlin
fun enqueue(
    lightContext: SealedLightContext,
    jobKey: String,
    inputData: Map<String, String> = emptyMap(),
    tag: String? = null,
): Boolean
```

Schedule a [LightJob] to run once.

If another instance is already enqueued under the same uniqueness slot ([tag] if
provided, otherwise [jobKey]), it is replaced.

@param lightContext context — obtain one from a [LightScreen] or
  another Light SDK entry point
@param jobKey the [LightJob.key] of the registered handler
@param inputData key/value pairs forwarded to the handler
@param tag optional override for the uniqueness slot. Use only when you genuinely
  need multiple concurrent instances of the same job. Most callers should leave
  this null.
@return true if enqueued; false if no @LightJob is registered for [jobKey]

#### `LightWork.enqueuePeriodic` (fun)

```kotlin
fun enqueuePeriodic(
    lightContext: SealedLightContext,
    jobKey: String,
    repeatInterval: Duration,
    inputData: Map<String, String> = emptyMap(),
    tag: String? = null,
): Boolean
```

Schedule a [LightJob] to run on a repeating interval.

@param lightContext the sandboxed context
@param jobKey the [LightJob.key] of the registered handler
@param repeatInterval how often the job should run. By default there's a 15 minute minimum. shorter intervals are rounded up.
@param inputData key/value pairs forwarded to the handler on every run
@param tag see [enqueue]. Defaults to [jobKey] — the common case for a periodic
  job is exactly one schedule per app.
@return true if enqueued; false if no @LightJob is registered for [jobKey]

#### `LightWork.cancel` (fun)

```kotlin
fun cancel(lightContext: SealedLightContext, jobKeyOrTag: String)
```

Cancel any one-time or periodic schedule under the given uniqueness slot. Pass the
`jobKey` to cancel a default-scheduled job, or the `tag` you supplied to [enqueue]
/ [enqueuePeriodic] to cancel a tagged instance.

#### `LightWork.observe` (fun)

```kotlin
fun observe(lightContext: SealedLightContext, jobKeyOrTag: String): Flow<LightJobState>
```

#### `LightWork.getState` (fun)

```kotlin
suspend fun getState(lightContext: SealedLightContext, jobKeyOrTag: String): LightJobState
```

Read the current state of a scheduled job, without subscribing.

Returns [LightJobState.NotScheduled] if nothing has been enqueued under
[jobKeyOrTag], or if WorkManager has pruned the record.

#### `LightWork.awaitCompletion` (fun)

```kotlin
suspend fun awaitCompletion(lightContext: SealedLightContext, jobKeyOrTag: String): LightJobState
```

Suspend until the job reaches a terminal state ([LightJobState.Succeeded],
[LightJobState.Failed], or [LightJobState.Cancelled]) and return it.

For periodic jobs this returns after the first cycle completes — subsequent cycles
keep running and can be watched with [observe].

### `LightJobWorkManagerWrapper` (class)

```kotlin
class LightJobWorkManagerWrapper(
    context: Context,
    workerParams: WorkerParameters,
) : CoroutineWorker(context, workerParams)
```

 WorkManager bridge — not for direct use by tools.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/AudioExceptions.kt

Package `com.thelightphone.sdk.audio`

### `LightAudioException` (class)

```kotlin
open class LightAudioException(message: String, cause: Throwable? = null) :
```

Base class for expected audio failures that a tool can report or recover from,
such as a busy device, unavailable microphone, or unsupported format.

Invalid arguments are programming errors and throw [IllegalArgumentException]
instead.

@param message caller-readable failure description
@param cause underlying platform failure, when available

### `LightAudioRecorderException` (class)

```kotlin
class LightAudioRecorderException(message: String, cause: Throwable? = null) :
```

Thrown by [LightAudioRecorder.start] when recording could not be started.

@param message caller-readable failure description
@param cause underlying platform failure, when available

### `LightAudioCaptureException` (class)

```kotlin
class LightAudioCaptureException(message: String, cause: Throwable? = null) :
```

Emitted as a failure from [LightAudioCapture.asFlow] when capture could not
start.

@param message caller-readable failure description
@param cause underlying platform failure, when available

### `LightAudioPlayerException` (class)

```kotlin
class LightAudioPlayerException(message: String, cause: Throwable? = null) :
```

 Thrown when detached playback cannot be created.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/AudioTypes.kt

Package `com.thelightphone.sdk.audio`

### `LightAudioUsage` (class)

```kotlin
enum class LightAudioUsage
```

 Describes how the platform should classify, process, and prioritize audio.

### `LightAudioPlayback` (class)

```kotlin
enum class LightAudioPlayback
```

 Whether playback is tied to the tool screen or survives leaving it.

### `LightPlaybackState` (class)

```kotlin
enum class LightPlaybackState
```

 Where a player is in preparing and playing its queue.

### `LightRepeatMode` (class)

```kotlin
enum class LightRepeatMode
```

 What a player repeats.

### `LightAudioErrorKind` (class)

```kotlin
enum class LightAudioErrorKind
```

 What went wrong during playback, at the granularity a tool can act on.

### `LightAudioError` (class)

```kotlin
data class LightAudioError(
    /** Actionable failure category. */
    val kind: LightAudioErrorKind,
    /** Stable media3 error-code name for logs and bug reports. */
    val diagnostic: String,
    /** Queue index that failed, or `-1` when unavailable. Follows queue edits. */
    val itemIndex: Int,
    /** [LightQueueItem.id] of the item that failed, or `null` when unavailable. */
    val itemId: String? = null,
)
```

 Current playback failure, using SDK-owned types shared by both playback modes.

### `RecorderConfig` (class)

```kotlin
data class RecorderConfig(
    val source: MicSource = MicSource.Mic,
    val sampleRate: Int = DEFAULT_SAMPLE_RATE,
    val channels: Int = 1
)
```

Recorder input and encoded-output configuration.

@property source microphone processing mode
@property sampleRate requested input sample rate in Hz
@property channels requested channel count; use `1` for mono or `2` for stereo

### `MicSource` (class)

```kotlin
enum class MicSource
```

 Selects processed or raw microphone input for recording and capture.

### `CaptureConfig` (class)

```kotlin
data class CaptureConfig(
    val sampleRate: Int = DEFAULT_SAMPLE_RATE,
    val bufferFrames: Int = DEFAULT_FRAMES_PER_BUFFER,
    val source: MicSource = MicSource.Unprocessed
)
```

Raw microphone capture configuration.

@property sampleRate requested PCM sample rate in Hz
@property bufferFrames preferred frames per emitted buffer. The platform
  minimum may increase the actual size
@property source microphone processing mode. [MicSource.Unprocessed] bypasses
  the platform DSP chain (AGC, noise suppression) but requires device support;
  [MicSource.Mic] is the always-available processed path

### `AudioCapabilities` (class)

```kotlin
data class AudioCapabilities(
    val sampleRate: Int
)
```

Audio values reported by the current device.

@property sampleRate native output sample rate in Hz

#### `AudioCapabilities.Companion` (object)

```kotlin
companion object
```

#### `AudioCapabilities.Companion.Default` (val)

```kotlin
val Default
```

 Conservative capabilities used when the platform reports no value.

### `LightMediaMetadata` (class)

```kotlin
data class LightMediaMetadata(
    val title: String,
    val artist: String? = null,
    val album: String? = null,
    val durationMs: Long? = null
)
```

Descriptive metadata associated with a player queue item.

@property title item title shown by playback surfaces
@property artist optional artist or creator name
@property album optional collection or album name
@property durationMs optional expected duration in milliseconds; this does
  not replace the player's resolved [LightAudioPlayer.durationMs]

### `LightStreamMetadata` (class)

```kotlin
data class LightStreamMetadata(
    val title: String?,
    val url: String?,
)
```

Raw ICY fields in a live metadata update from a stream such as Icecast or
SHOUTcast. A field that did not appear in the update is `null`.

@property title raw `StreamTitle`, often formatted as "Artist - Title".
An explicitly empty title is `""`, not `null`.
@property url raw `StreamUrl` announced by the stream, if any

### `LightAudioSource` (interface)

```kotlin
sealed interface LightAudioSource
```

 Location of audio that can be added to a [LightAudioPlayer] queue.

#### `LightAudioSource.FileSource` (class)

```kotlin
data class FileSource(val file: java.io.File) : LightAudioSource
```

 A [file] accessible to the application.

#### `LightAudioSource.AssetSource` (class)

```kotlin
data class AssetSource(val assetPath: String) : LightAudioSource
```

 A bundled [assetPath] relative to the application's assets directory.

#### `LightAudioSource.UrlSource` (class)

```kotlin
data class UrlSource(val url: String) : LightAudioSource
```

 A local or remote [url] supported by the platform player.

### `LightStreamDisplay` (class)

```kotlin
enum class LightStreamDisplay
```

 How a detached player uses live metadata in the system's now-playing display.

### `LightAudioItem` (class)

```kotlin
data class LightAudioItem(
    val source: LightAudioSource,
    val metadata: LightMediaMetadata,
    val id: String? = null,
    val usage: LightAudioUsage? = null,
)
```

One player queue entry.

@property source playable media location
@property metadata descriptive values forwarded to playback surfaces
@property id stable identity and cache key, globally unique for each distinct
  piece of audio and stable over time. Defaults to the source URL; rotating
  signed URLs need an explicit id to reuse cached bytes.
@property usage how this item plays while it is current, overriding the
  player's [LightPlayerSpec.usage]: audio processing, the lock screen
  controls (previous/next for [LightAudioUsage.Music], ±15s for
  [LightAudioUsage.Speech]) and the usage LightOS reads. Only
  [LightAudioUsage.Music] and [LightAudioUsage.Speech]; others are ignored
  with a warning. Null follows the player.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudio.kt

Package `com.thelightphone.sdk.audio`

### `LightPlayerSpec` (class)

```kotlin
data class LightPlayerSpec(
    val usage: LightAudioUsage = LightAudioUsage.Music,
    val playback: LightAudioPlayback = LightAudioPlayback.Attached,
    val cache: LightMediaCache? = null,
    val streamDisplay: LightStreamDisplay = LightStreamDisplay.Off,
)
```

@property usage how items without their own [LightAudioItem.usage] play.
  Part of a detached session's identity: a later player must request the
  same one, even while the current item plays with a different usage.
@property streamDisplay how the detached session uses live stream metadata
  in now playing. Ignored for attached playback.

### `LightAudio` (interface)

```kotlin
interface LightAudio
```

#### `LightAudio.capabilities` (val)

```kotlin
val capabilities: AudioCapabilities
```

#### `LightAudio.newPlayer` (fun)

```kotlin
fun newPlayer(spec: LightPlayerSpec = LightPlayerSpec()): LightAudioPlayer
```

#### `LightAudio.newRecorder` (fun)

```kotlin
fun newRecorder(cfg: RecorderConfig = RecorderConfig()): LightAudioRecorder
```

#### `LightAudio.newCapture` (fun)

```kotlin
fun newCapture(cfg: CaptureConfig = CaptureConfig()): LightAudioCapture
```

#### `LightAudio.newVoice` (fun)

```kotlin
fun newVoice(
    usage: LightAudioUsage = LightAudioUsage.Music,
    sampleRate: Int = capabilities.sampleRate,
): LightAudioVoice
```

### `DefaultLightAudio` (class)

Annotations: `@JvmInline`

```kotlin
value class DefaultLightAudio(
    private val sealedActivity: SealedLightActivity
) : LightAudio
```

 Factory for creating audio components without exposing an Android context.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudioCapture.kt

Package `com.thelightphone.sdk.audio`

### `LightAudioCapture` (class)

```kotlin
class LightAudioCapture internal constructor(
    private val config: CaptureConfig
)
```

Captures microphone input as mono signed 16-bit PCM buffers.

Collection owns capture lifetime: cancelling collection stops the microphone.
Use only one active collector per instance; create another capture for
concurrent consumers.

#### `LightAudioCapture.asFlow` (fun)

```kotlin
fun asFlow(): Flow<ShortArray>
```

Returns a conflated cold flow of PCM buffers at the configured sample
rate. Each collection starts microphone capture and cancellation stops it.
Slow collectors receive the newest available buffer. The tool must hold
`android.permission.RECORD_AUDIO` while collecting.

@throws LightAudioCaptureException from collection when the format is
  unsupported or the microphone cannot be created or started

## sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudioPlayer.kt

Package `com.thelightphone.sdk.audio`

### `LightAudioPlayerAvailability` (class)

```kotlin
enum class LightAudioPlayerAvailability
```

 Whether a [LightAudioPlayer] is initializing, accepts commands, or is terminal.

### `LightAudioPlayer` (class)

Annotations: `@OptIn(UnstableApi::class)`

```kotlin
class LightAudioPlayer internal constructor(
    context: Context,
    spec: LightPlayerSpec = LightPlayerSpec(),
    private val onRelease: () -> Unit = {},
)
```

Plays a queue of local, bundled, or remote audio with observable playback
state.

Transient focus loss pauses and later resumes playback; duckable loss lowers
volume. Call [release] when the owning screen is destroyed.

#### `LightAudioPlayer.positionMs` (val)

```kotlin
val positionMs: StateFlow<Long>
```

 Current position in milliseconds, updated while playing.

#### `LightAudioPlayer.durationMs` (val)

```kotlin
val durationMs: StateFlow<Long>
```

 Resolved duration in milliseconds, or `0` while unknown/unavailable.

#### `LightAudioPlayer.isPlaying` (val)

```kotlin
val isPlaying: StateFlow<Boolean>
```

 Whether the platform is actively advancing playback.

#### `LightAudioPlayer.playWhenReady` (val)

```kotlin
val playWhenReady: StateFlow<Boolean>
```

Whether playback is wanted. Unlike [isPlaying], stays `true` while
buffering and after the queue ends.

#### `LightAudioPlayer.playbackState` (val)

```kotlin
val playbackState: StateFlow<LightPlaybackState>
```

 Whether the player is idle, buffering, ready, or past the end of its queue.

#### `LightAudioPlayer.currentMediaItemIndex` (val)

```kotlin
val currentMediaItemIndex: StateFlow<Int>
```

 Current queue index, or `-1` when the queue is empty.

#### `LightAudioPlayer.queue` (val)

```kotlin
val queue: StateFlow<List<LightQueueItem>>
```

 Queue entries visible to this player, including edits by another controller.

#### `LightAudioPlayer.deviceVolume` (val)

```kotlin
val deviceVolume: StateFlow<Float>
```

 The phone's media volume, from `0` to `1`, including changes made outside the tool.

#### `LightAudioPlayer.error` (val)

```kotlin
val error: StateFlow<LightAudioError?>
```

 Current playback failure, or `null` after successful re-preparation.

#### `LightAudioPlayer.streamMetadata` (val)

```kotlin
val streamMetadata: StateFlow<LightStreamMetadata?>
```

Latest raw ICY title and/or URL reported by the current item, or `null` when
it has reported neither. An explicitly empty title is preserved.
Available for progressive HTTP streams that provide ICY metadata, in both
playback modes. This does not control the system's now-playing display.

#### `LightAudioPlayer.availability` (val)

```kotlin
val availability: StateFlow<LightAudioPlayerAvailability>
```

 Connection and command-acceptance lifecycle of this player.

#### `LightAudioPlayer.speed` (var)

```kotlin
var speed: Float
```

 Playback rate, clamped to a minimum positive rate.

#### `LightAudioPlayer.repeatMode` (var)

```kotlin
var repeatMode: LightRepeatMode
```

 What to repeat. Applies in a detached session after this handle is released too.

#### `LightAudioPlayer.volume` (var)

```kotlin
var volume: Float
```

 This player's volume, clamped to `0..1`. Does not change the phone's volume.

#### `LightAudioPlayer.setDeviceVolume` (fun)

```kotlin
fun setDeviceVolume(volume: Float)
```

Sets the phone's media volume to the step nearest [volume], clamped to
`0..1`. Affects everything that plays at media volume.

#### `LightAudioPlayer.setSource` (fun)

```kotlin
fun setSource(file: File)
```

 Replaces the queue with [file] and prepares it for playback.

#### `LightAudioPlayer.setMediaQueue` (fun)

```kotlin
fun setMediaQueue(
    items: List<LightAudioItem>,
    startIndex: Int = 0,
    startPositionMs: Long = 0L,
)
```

Replaces and prepares the queue, selecting [startIndex] at
[startPositionMs]. A position of `0` uses the item's default position. An
empty list clears playback and ignores both.

@throws IllegalArgumentException when a non-empty queue has an invalid
  [startIndex] or a negative [startPositionMs]

#### `LightAudioPlayer.addMediaItem` (fun)

```kotlin
fun addMediaItem(item: LightAudioItem)
```

Appends [item] to the queue.

#### `LightAudioPlayer.addMediaItem` (fun)

```kotlin
fun addMediaItem(index: Int, item: LightAudioItem)
```

Inserts [item] at [index], shifting later items back. An [index] past the
end appends.

@throws IllegalArgumentException when [index] is negative

#### `LightAudioPlayer.addMediaItems` (fun)

```kotlin
fun addMediaItems(index: Int, items: List<LightAudioItem>)
```

Inserts [items] at [index] in one queue update, shifting later items back.
An [index] past the end appends.

@throws IllegalArgumentException when [index] is negative

#### `LightAudioPlayer.removeMediaItem` (fun)

```kotlin
fun removeMediaItem(index: Int)
```

Removes the item at [index]. Removing the current item advances to the
next one. An [index] past the end changes nothing.

@throws IllegalArgumentException when [index] is negative

#### `LightAudioPlayer.moveMediaItem` (fun)

```kotlin
fun moveMediaItem(fromIndex: Int, toIndex: Int)
```

Moves the item at [fromIndex] to [toIndex] without interrupting playback
of the current item. A [toIndex] past the end moves to the end, and a
[fromIndex] past the end changes nothing.

@throws IllegalArgumentException when either index is negative

#### `LightAudioPlayer.replaceMediaItem` (fun)

```kotlin
fun replaceMediaItem(index: Int, item: LightAudioItem)
```

Replaces the item at [index] with [item]. An [index] past the end changes
nothing. Replacing the current item restarts it from the beginning; seek
afterwards to resume where it was.

To swap an expired URL for a fresh one, give [item] the same
[LightAudioItem.id] as the item it replaces. Cached bytes are filed under
the id, so the new URL reuses what the old one already downloaded.

@throws IllegalArgumentException when [index] is negative

#### `LightAudioPlayer.replaceMediaItems` (fun)

```kotlin
fun replaceMediaItems(fromIndex: Int, toIndex: Int, items: List<LightAudioItem>)
```

Replaces the items from [fromIndex] up to but not including [toIndex] with
[items] in one queue update. The sizes may differ: an empty range inserts,
and empty [items] removes. A [toIndex] past the end stops at the end, and a
[fromIndex] past the end changes nothing. Playback of the current item is
uninterrupted when it is outside the range. When it is inside, playback
moves to the first of [items] from its beginning, or with empty [items] to
the item after the range, as [removeMediaItem] does.

@throws IllegalArgumentException when [fromIndex] is negative or greater
  than [toIndex]

#### `LightAudioPlayer.play` (fun)

```kotlin
fun play()
```

Start or resume playback if audio focus is available. An idle player is
prepared first, and an ended one restarts its current item.

Observe [isPlaying] for the actual playback state.

#### `LightAudioPlayer.pause` (fun)

```kotlin
fun pause()
```

 Pauses playback.

#### `LightAudioPlayer.stop` (fun)

```kotlin
fun stop()
```

 Stops playback and returns to position zero.

#### `LightAudioPlayer.seekTo` (fun)

```kotlin
fun seekTo(ms: Long)
```

 Seeks to [ms], clamped to the resolved duration. Unknown duration clamps to zero.

#### `LightAudioPlayer.skipToNext` (fun)

```kotlin
fun skipToNext()
```

 Selects the next queue item when one exists.

#### `LightAudioPlayer.skipToPrevious` (fun)

```kotlin
fun skipToPrevious()
```

 Selects the previous queue item when one exists.

#### `LightAudioPlayer.seekToDefaultPosition` (fun)

```kotlin
fun seekToDefaultPosition(index: Int)
```

Selects the queue item at [index], starting it at the beginning. An index past the end
changes nothing.

#### `LightAudioPlayer.awaitReady` (fun)

```kotlin
suspend fun awaitReady(): Boolean
```

 Waits for connection, returning `false` if this player is released first.

#### `LightAudioPlayer.release` (fun)

```kotlin
fun release()
```

Releases this handle. Attached playback stops; detached playback continues
until [stop] is called or the service's idle rule fires. Idempotent.

### `LightQueueItem` (class)

```kotlin
data class LightQueueItem(
    val id: String,
    val metadata: LightMediaMetadata,
    val usage: LightAudioUsage? = null,
)
```

A queue entry as the player holds it.

@property usage the item's own [LightAudioItem.usage], or null when it follows the player

### `NO_MEDIA_ITEM` (val)

```kotlin
const val NO_MEDIA_ITEM
```

 Queue index reported when a player has no media item.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudioRecorder.kt

Package `com.thelightphone.sdk.audio`

### `LightAudioRecorder` (class)

```kotlin
class LightAudioRecorder internal constructor(
    private val context: Context,
    private val config: RecorderConfig
)
```

Records microphone input to an MPEG-4 file with AAC audio.

Call [release] when the owning screen is destroyed.

#### `LightAudioRecorder.start` (fun)

```kotlin
fun start(file: File)
```

Starts a new recording at [file], cancelling any active recording first.
Parent directories are created as needed and partial output is deleted on
failure. The tool must hold `android.permission.RECORD_AUDIO`.

@throws LightAudioRecorderException when the platform cannot prepare or
  start recording

#### `LightAudioRecorder.stop` (fun)

```kotlin
fun stop(): Long
```

Stops and finalizes the active recording.

@return elapsed recording milliseconds, or `0` when inactive or when the
  platform rejects the recording. Invalid output is deleted.

#### `LightAudioRecorder.cancel` (fun)

```kotlin
fun cancel()
```

 Cancels the active recording and deletes its output. Idempotent.

#### `LightAudioRecorder.release` (fun)

```kotlin
fun release()
```

 Releases recorder resources by cancelling any active recording.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightAudioVoice.kt

Package `com.thelightphone.sdk.audio`

### `LightAudioVoice` (class)

```kotlin
class LightAudioVoice internal constructor(
    context: Context,
    private val usage: LightAudioUsage,
    private val sampleRate: Int,
)
```

Plays short mono 16-bit PCM buffers at [sampleRate] with transient audio
focus.

Only one buffer sounds at a time; [play] re-triggers the voice. For polyphony,
create several voices and play across them so the platform can mix the tracks.

#### `LightAudioVoice.play` (fun)

Annotations: `@Synchronized`

```kotlin
fun play(pcm: ShortArray)
```

Play [pcm] as mono 16-bit audio at the voice's sample rate, re-triggering
if the voice is already sounding.

Does nothing for empty input, after [release], or when audio focus or
output is unavailable.

#### `LightAudioVoice.stop` (fun)

Annotations: `@Synchronized`

```kotlin
fun stop()
```

 Stops the current buffer and abandons transient audio focus.

#### `LightAudioVoice.release` (fun)

Annotations: `@Synchronized`

```kotlin
fun release()
```

 Permanently releases the voice and its audio track. Idempotent.

## sdk/client/src/main/kotlin/com/thelightphone/sdk/audio/LightMediaCache.kt

Package `com.thelightphone.sdk.audio`

### `LightMediaCache` (class)

```kotlin
data class LightMediaCache(
    val name: String,
    val sizeBytes: Long,
)
```

A named on-disk store of streamed media bytes, kept under the tool's own
cache storage.

The SDK opens the store, wires it into the player it builds, and shares one
per directory across the process. Bytes are filed under [LightAudioItem.id],
so an item whose location changes still finds what it cached. The bytes read
longest ago are discarded to stay under [sizeBytes]. A name opened again in
the same process must use the same [sizeBytes].

DASH segments are filed under their own URLs, so re-resolved DASH URLs do not
reuse what the old ones cached.

@property name directory name: letters, digits, `-`, and `_` only
@property sizeBytes the most the store may hold

## sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/LightIsoDep.kt

Package `com.thelightphone.sdk.nfc`

### `LightIsoDep` (class)

```kotlin
class LightIsoDep internal constructor(
    private val isoDep: IsoDep,
)
```

#### `LightIsoDep.maxTransceiveLength` (val)

```kotlin
val maxTransceiveLength: Int
```

#### `LightIsoDep.timeoutMs` (var)

```kotlin
var timeoutMs: Int
```

#### `LightIsoDep.transceive` (fun)

```kotlin
suspend fun transceive(command: ByteArray): ByteArray
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/LightNfc.kt

Package `com.thelightphone.sdk.nfc`

### `LightNfc` (interface)

```kotlin
interface LightNfc
```

#### `LightNfc.availability` (val)

```kotlin
val availability: LightNfcAvailability
```

#### `LightNfc.newReader` (fun)

```kotlin
fun newReader(config: LightNfcReaderConfig = LightNfcReaderConfig()): LightNfcReader
```

### `DefaultLightNfc` (class)

Annotations: `@JvmInline`

```kotlin
value class DefaultLightNfc(
    private val sealedActivity: SealedLightActivity
) : LightNfc
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/LightNfcReader.kt

Package `com.thelightphone.sdk.nfc`

### `LightNfcReader` (class)

```kotlin
class LightNfcReader internal constructor(
    private val activity: LightActivity,
    private val config: LightNfcReaderConfig,
)
```

#### `LightNfcReader.asFlow` (fun)

```kotlin
fun asFlow(): Flow<LightNfcTap>
```

#### `LightNfcReader.awaitTap` (fun)

```kotlin
suspend fun awaitTap(): LightNfcTap
```

#### `LightNfcReader.withIsoDep` (fun)

```kotlin
suspend fun <T> withIsoDep(block: suspend (LightIsoDep) -> T): T
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/LightNfcTypes.kt

Package `com.thelightphone.sdk.nfc`

### `LightNfcAvailability` (class)

```kotlin
enum class LightNfcAvailability
```

#### `LightNfcAvailability.isReady` (val)

```kotlin
val isReady: Boolean
```

### `LightNfcTechnology` (class)

```kotlin
enum class LightNfcTechnology
```

#### `LightNfcTechnology.Companion` (object)

```kotlin
companion object
```

#### `LightNfcTechnology.Companion.All` (val)

```kotlin
val All: Set<LightNfcTechnology>
```

### `LightNfcReaderConfig` (class)

```kotlin
data class LightNfcReaderConfig(
    val technologies: Set<LightNfcTechnology> = LightNfcTechnology.All,
    val skipNdefCheck: Boolean = false,
    val platformSounds: Boolean = true,
    val presenceCheckDelayMs: Int? = null,
)
```

### `LightNfcRecord` (interface)

```kotlin
sealed interface LightNfcRecord
```

#### `LightNfcRecord.Text` (class)

```kotlin
data class Text(val value: String, val languageTag: String) : LightNfcRecord
```

#### `LightNfcRecord.Uri` (class)

```kotlin
data class Uri(val value: String) : LightNfcRecord
```

#### `LightNfcRecord.Binary` (class)

```kotlin
class Binary(val mimeType: String?, val bytes: ByteArray) : LightNfcRecord
```

### `LightNfcTap` (class)

```kotlin
data class LightNfcTap(
    val serialNumber: String,
    val records: List<LightNfcRecord>,
)
```

#### `LightNfcTap.text` (val)

```kotlin
val text: String?
```

#### `LightNfcTap.uri` (val)

```kotlin
val uri: String?
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/nfc/NfcExceptions.kt

Package `com.thelightphone.sdk.nfc`

### `LightNfcException` (class)

```kotlin
open class LightNfcException(message: String, cause: Throwable? = null) :
```

### `LightNfcUnavailableException` (class)

```kotlin
class LightNfcUnavailableException(message: String, cause: Throwable? = null) :
```

### `LightNfcReadException` (class)

```kotlin
class LightNfcReadException(message: String, cause: Throwable? = null) :
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/textentry/LightEditText.kt

Package `com.thelightphone.sdk.textentry`

### `LightTextEditResult` (interface)

```kotlin
sealed interface LightTextEditResult
```

 how the user finished [SimpleLightScreen.editText]

#### `LightTextEditResult.Submitted` (class)

```kotlin
data class Submitted(val text: String) : LightTextEditResult
```

#### `LightTextEditResult.BottomBarItem` (class)

```kotlin
data class BottomBarItem(val text: String, val item: LightBottomBarItem) : LightTextEditResult
```

 they hit [item], one of the bottom bar items passed to editText

#### `LightTextEditResult.Cancelled` (object)

```kotlin
data object Cancelled : LightTextEditResult
```

## sdk/client/src/main/kotlin/com/thelightphone/sdk/textentry/LightTextEntry.kt

Package `com.thelightphone.sdk.textentry`

### `LightTextEntry` (class)

```kotlin
class LightTextEntry internal constructor(context: Context)
```

Full-screen text entry in the keyboard app, whichever one the server says handles it (see
[LightServiceMethod.GetKeyboardPackage]).

Text is shared through files rather than intents, so large text works too. The keyboard is only
granted the two files of the current entry, and the grants are revoked as soon as it ends.

One entry is open at a time per app: starting another cancels the previous one, which then
returns null.

#### `LightTextEntry.isKeyboardAvailable` (val)

```kotlin
val isKeyboardAvailable: Boolean?
```

 whether there's a keyboard to enter text with, as last checked. null if it hasn't been checked yet

#### `LightTextEntry.enterText` (fun)

```kotlin
suspend fun enterText(
    initialText: String = "",
    request: TextEntryRequest = TextEntryRequest(),
): TextEntryClient.Result?
```

Opens the keyboard on [initialText], showing [request] (a title, a layout and the actions
the user can finish with), and returns the action the user hit along with what they
entered, or null if they cancelled. Throws [ActivityNotFoundException] if there's no
keyboard to enter text with.

#### `LightTextEntry.enterTextStream` (fun)

```kotlin
suspend fun enterTextStream(
    initialText: String = "",
    request: TextEntryRequest = TextEntryRequest(),
): TextEntryClient.StreamResult?
```

[enterText], but what the user entered comes back as a stream instead of being read into
memory first. read it off the main thread, once, and close it when done (it's [java.io.Closeable],
so use { } works). Returns null if they cancelled. Throws [ActivityNotFoundException] if
there's no keyboard to enter text with. You probably don't need to use this.

#### `LightTextEntry.editFile` (fun)

```kotlin
suspend fun editFile(
    source: File? = null,
    request: TextEntryRequest = TextEntryRequest(),
): TextEntryClient.FileResult?
```

Opens the keyboard on the contents of [source] (empty if null), showing [request], and
returns the action the user hit along with a file holding what they entered, or null if
they cancelled. [source] is only read. The caller owns the returned file and should delete
it when done. Throws [ActivityNotFoundException] if there's no keyboard to enter text with.
