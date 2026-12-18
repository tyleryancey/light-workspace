# Light SDK API: `ui`

_Generated from `lightphone/light-sdk` @ `f42dc89cbe4b` (2026-12-17), sdkVersion **0.4.7**. Do not edit by hand: rerun `scripts/generate.py`._

The sdk:ui Compose component library tools are expected to build their screens from.

## Files

- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/LightVibrator.kt](#sdkuisrcmainkotlincomthelightphonesdklightvibratorkt) — `VibrationAmplitude`, `vibrationAmplitudesOf`, `LightVibrationUsage`, `LightVibrationWaveform`, `LightVibrator`, `ContextLightVibrator`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightBarButton.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightbarbuttonkt) — `LightBarButton`, `LightBarButtonDefaults`, `LightTopBarButton`, `LightBottomBarItem`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightBottomBar.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightbottombarkt) — `LightBottomBar`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightClickable.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightclickablekt) — `LocalHapticsEnabled`, `lightClickable`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightCodeScanner.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightcodescannerkt) — `LightBarcodeFormats`, `LightScannedBarcode`, `LightCodeScanner`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightExternalTextEntry.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightexternaltextentrykt) — `LightExternalTextEntry`, `LocalExternalTextEntry`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightFont.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightfontkt) — `lightFontFamily`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightFullscreenModal.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightfullscreenmodalkt) — `LightFullscreenModal`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightGrid.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightgridkt) — `LightGrid`, `gridUnitsAsDp`, `verticalGridUnitsAsDp`, `designVerticalPxToSp`, `designVerticalPxToDp`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightIcon.kt](#sdkuisrcmainkotlincomthelightphonesdkuilighticonkt) — `LightSurfaceScheme`, `LightIcon`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightIcons.kt](#sdkuisrcmainkotlincomthelightphonesdkuilighticonskt) — `LightIconConfiguration`, `LightIcons`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightKeyHandler.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightkeyhandlerkt) — `LightKeyHandler`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightModalManager.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightmodalmanagerkt) — `LightModal`, `LightModalManager`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightNfcTapReader.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightnfctapreaderkt) — `LightNfcTapState`, `LightNfcTapReader`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightProgressBar.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightprogressbarkt) — `LightProgressBar`, `LightTouchableProgressBar`, `LightProgressBarPreview`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightScrollView.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightscrollviewkt) — `LightScrollBarPosition`, `scrollBarGutterUnits`, `scrollViewContentWidthUnits`, `LightScrollView`, `LightLazyScrollView`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightText.kt](#sdkuisrcmainkotlincomthelightphonesdkuilighttextkt) — `LightTextVariant`, `LightText`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightTextField.kt](#sdkuisrcmainkotlincomthelightphonesdkuilighttextfieldkt) — `LightTextFieldUnderlineStyle`, `LightTextField`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightTextInputEditor.kt](#sdkuisrcmainkotlincomthelightphonesdkuilighttextinputeditorkt) — `LightTextInputEditor`, `LightTextEntryActionIds`, `lightTextEntryRequest`, `LightTextInputEditor`, `Companion`, `defaultKeyboardOptions`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightTheme.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightthemekt) — `inferredSurfaceScheme`, `LightColors`, `LightTypography`, `LightThemeColors`, `rememberLightTypography`, `LocalLightColors`, `LocalLightTypography`, `LocalLightSurfaceScheme`, `LightThemeTokens`, `LightTheme`, `LightColorsPreviewProvider`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightThemeController.kt](#sdkuisrcmainkotlincomthelightphonesdkuilightthemecontrollerkt) — `LightThemeController`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightTopBar.kt](#sdkuisrcmainkotlincomthelightphonesdkuilighttopbarkt) — `LightTopBarCenter`, `LightTopBar`
- [sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/keyboard/LightEmbeddedLp3Keyboard.kt](#sdkuisrcmainkotlincomthelightphonesdkuikeyboardlightembeddedlp3keyboardkt) — `LightEmbeddedLp3Keyboard`

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/LightVibrator.kt

Package `com.thelightphone.sdk`

### `VibrationAmplitude` (class)

Annotations: `@JvmInline`

```kotlin
value class VibrationAmplitude(val value: Int)
```

### `vibrationAmplitudesOf` (fun)

```kotlin
fun vibrationAmplitudesOf(vararg values: Int): List<VibrationAmplitude>
```

### `LightVibrationUsage` (class)

```kotlin
enum class LightVibrationUsage
```

### `LightVibrationWaveform` (class)

```kotlin
class LightVibrationWaveform(
    val durations: List<Duration>,
    val amplitudes: List<VibrationAmplitude>,
)
```

Segment `i` lasts `durations[i]` at intensity `amplitudes[i]`,
where `0` is off and `255` is the motor's maximum.

#### `LightVibrationWaveform.duration` (val)

```kotlin
val duration: Duration get()
```

### `LightVibrator` (interface)

```kotlin
interface LightVibrator
```

#### `LightVibrator.click` (fun)

```kotlin
fun click()
```

#### `LightVibrator.vibrate` (fun)

```kotlin
fun vibrate(duration: Duration)
```

#### `LightVibrator.vibrate` (fun)

```kotlin
fun vibrate(duration: Duration, amplitude: VibrationAmplitude)
```

#### `LightVibrator.vibrate` (fun)

```kotlin
fun vibrate(waveform: LightVibrationWaveform, usage: LightVibrationUsage)
```

#### `LightVibrator.cancel` (fun)

```kotlin
fun cancel()
```

### `ContextLightVibrator` (class)

```kotlin
class ContextLightVibrator(context: Context) : LightVibrator
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightBarButton.kt

Package `com.thelightphone.sdk.ui`

### `LightBarButton` (interface)

```kotlin
sealed interface LightBarButton
```

#### `LightBarButton.onClick` (val)

```kotlin
val onClick: (() -> Unit)?
```

#### `LightBarButton.contentDescription` (val)

```kotlin
val contentDescription: String?
```

#### `LightBarButton.enabled` (val)

```kotlin
val enabled: Boolean
```

#### `LightBarButton.Text` (class)

```kotlin
data class Text(
    val text: String,
    override val contentDescription: String? = null,
    override val enabled: Boolean = true,
    override val onClick: (() -> Unit)?,
) : LightBarButton
```

#### `LightBarButton.Icon` (class)

```kotlin
data class Icon(
    val painter: Painter,
    override val onClick: (() -> Unit)?,
    override val contentDescription: String? = null,
    val sizeUnits: Float = LightBarButtonDefaults.ICON_SIZE_UNITS,
    override val enabled: Boolean = true
) : LightBarButton
```

).
used for custom icons (your own painter

for LightOS icons, prefer [LightBarButton.LightIcon].

#### `LightBarButton.LightIcon` (class)

```kotlin
data class LightIcon(
    val icon: LightIconConfiguration,
    override val onClick: (() -> Unit)?,
    override val contentDescription: String? = icon.name,
    val sizeUnits: Float = LightBarButtonDefaults.ICON_SIZE_UNITS,
    override val enabled: Boolean = true
) : LightBarButton
```

LightOS icon (from [LightIcons]).

### `LightBarButtonDefaults` (object)

```kotlin
object LightBarButtonDefaults
```

#### `LightBarButtonDefaults.ICON_SIZE_UNITS` (val)

```kotlin
const val ICON_SIZE_UNITS
```

### `LightTopBarButton` (typealias)

```kotlin
typealias LightTopBarButton
```

### `LightBottomBarItem` (typealias)

```kotlin
typealias LightBottomBarItem
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightBottomBar.kt

Package `com.thelightphone.sdk.ui`

### `LightBottomBar` (fun)

Annotations: `@Composable`

```kotlin
fun LightBottomBar(
    items: List<LightBottomBarItem?>,
    modifier: Modifier = Modifier,
    topPadding: Dp = 0.dp,
)
```

Bottom action bar matching LightOS ActionBar

- allows up to 5 items (icons or custom painters)
- if any item is [LightBottomBarItem.Text], at most 3 items are allowed

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightClickable.kt

Package `com.thelightphone.sdk.ui`

### `LocalHapticsEnabled` (val)

```kotlin
val LocalHapticsEnabled
```

Will be periodically set based on server preferences, see:
[com.thelightphone.sdk.shared.LightServiceMethod.GetUserPreferences].

### `lightClickable` (fun)

```kotlin
fun Modifier.lightClickable(
    enabled: Boolean = true,
    // will be &&'ed with the user's global haptics preference
    hapticsEnabled: Boolean = true,
    onClickLabel: String? = null,
    role: Role? = null,
    onClick: () -> Unit,
): Modifier
```

Makes content clickable without displaying a visual press indication.

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightCodeScanner.kt

Package `com.thelightphone.sdk.ui`

### `LightBarcodeFormats` (object)

```kotlin
object LightBarcodeFormats
```

Barcode format constants for [LightCodeScanner]'s `formats` parameter.
Mirrors ML Kit's `Barcode.FORMAT_*` values (stable public constants, inlined
at compile time) so callers can name formats without the ML Kit artifact on
their compile classpath.

#### `LightBarcodeFormats.CODE_128` (val)

```kotlin
const val CODE_128
```

#### `LightBarcodeFormats.CODE_39` (val)

```kotlin
const val CODE_39
```

#### `LightBarcodeFormats.CODE_93` (val)

```kotlin
const val CODE_93
```

#### `LightBarcodeFormats.CODABAR` (val)

```kotlin
const val CODABAR
```

#### `LightBarcodeFormats.DATA_MATRIX` (val)

```kotlin
const val DATA_MATRIX
```

#### `LightBarcodeFormats.EAN_13` (val)

```kotlin
const val EAN_13
```

#### `LightBarcodeFormats.EAN_8` (val)

```kotlin
const val EAN_8
```

#### `LightBarcodeFormats.ITF` (val)

```kotlin
const val ITF
```

#### `LightBarcodeFormats.QR` (val)

```kotlin
const val QR
```

#### `LightBarcodeFormats.UPC_A` (val)

```kotlin
const val UPC_A
```

#### `LightBarcodeFormats.UPC_E` (val)

```kotlin
const val UPC_E
```

#### `LightBarcodeFormats.PDF417` (val)

```kotlin
const val PDF417
```

#### `LightBarcodeFormats.AZTEC` (val)

```kotlin
const val AZTEC
```

#### `LightBarcodeFormats.QR_ONLY` (val)

```kotlin
val QR_ONLY: List<Int>
```

 QR only — the default for the QR-specific client wrapper.

#### `LightBarcodeFormats.COMMON` (val)

```kotlin
val COMMON: List<Int>
```

 The symbologies a code-wallet/ticketing flow scans.

### `LightScannedBarcode` (class)

```kotlin
data class LightScannedBarcode(
    val value: String,
    val format: Int,
    val rawBytes: ByteArray? = null,
)
```

A barcode decoded by the scanner: the decoded text value, the format as an
ML Kit `Barcode.FORMAT_*` constant (compare against [LightBarcodeFormats]),
and the raw payload bytes (present when the payload is binary rather than
text, e.g. an Aztec ticketing code).

### `LightCodeScanner` (fun)

Annotations: `@Composable`

```kotlin
fun LightCodeScanner(
    onBack: () -> Unit,
    modifier: Modifier = Modifier,
    title: String,
    checkCameraPermission: suspend () -> Result<Boolean>,
    launchCameraPermissionRequest: suspend () -> Unit,
    formats: List<Int>,
    onScannedBarcode: (LightScannedBarcode) -> Unit,
)
```

Full-screen code scanner: live camera preview, dimmed overlay with viewfinder,
top-bar back, and [onScannedBarcode] with the decoded result (format +
raw payload bytes). The client library's `LightQrCodeScanner` is a
QR-specific wrapper around this that handles the camera permission RPC.

The decoder scans the symbologies listed in [formats] (e.g. [LightBarcodeFormats].
constants).

Host apps must declare [Manifest.permission.CAMERA].

When handling [onScannedBarcode], defer navigation to a [LaunchedEffect] (or similar)
and pop the scanner before pushing the next screen, e.g. `goBack()` then `navigateTo(...)`.

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightExternalTextEntry.kt

Package `com.thelightphone.sdk.ui`

### `LightExternalTextEntry` (interface)

```kotlin
interface LightExternalTextEntry
```

Full-screen text entry in a separate keyboard app, used by [LightTextInputEditor] in place of
its embedded keyboard when one is available.

#### `LightExternalTextEntry.isAvailable` (val)

```kotlin
val isAvailable: Boolean?
```

whether there's a keyboard app, as last checked. null if it hasn't been checked yet. lets the
editor skip building its embedded keyboard when the keyboard app is about to open over it.

#### `LightExternalTextEntry.enterText` (fun)

```kotlin
suspend fun enterText(initialText: String, request: TextEntryRequest): Result
```

 opens the keyboard on [initialText], showing [request], and suspends until the user is done

#### `LightExternalTextEntry.Result` (interface)

```kotlin
sealed interface Result
```

#### `LightExternalTextEntry.Result.Saved` (class)

```kotlin
data class Saved(val actionId: String, val text: String) : Result
```

 the user finished with the action [actionId]

#### `LightExternalTextEntry.Result.Cancelled` (object)

```kotlin
data object Cancelled : Result
```

#### `LightExternalTextEntry.Result.Unavailable` (object)

```kotlin
data object Unavailable : Result
```

 there's no keyboard app to enter text with

### `LocalExternalTextEntry` (val)

```kotlin
val LocalExternalTextEntry
```

Provided by the client's LightActivity, backed by its LightTextEntry. null where there's no
external text entry, e.g. previews.

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightFont.kt

Package `com.thelightphone.sdk.ui`

### `lightFontFamily` (fun)

```kotlin
fun lightFontFamily(context: Context): FontFamily
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightFullscreenModal.kt

Package `com.thelightphone.sdk.ui`

### `LightFullscreenModal` (fun)

Annotations: `@Composable`

```kotlin
fun LightFullscreenModal(
    message: String,
    onClose: () -> Unit,
    modifier: Modifier = Modifier,
)
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightGrid.kt

Package `com.thelightphone.sdk.ui`

### `LightGrid` (object)

```kotlin
object LightGrid
```

LP3 grid dimensions from `LightOS/src/ui/constants.ts`.

#### `LightGrid.WIDTH` (val)

```kotlin
const val WIDTH
```

#### `LightGrid.HEIGHT` (val)

```kotlin
const val HEIGHT
```

### `gridUnitsAsDp` (fun)

Annotations: `@Composable`

```kotlin
fun Float.gridUnitsAsDp(): Dp
```

### `verticalGridUnitsAsDp` (fun)

Annotations: `@Composable`

```kotlin
fun Float.verticalGridUnitsAsDp(): Dp
```

### `designVerticalPxToSp` (fun)

Annotations: `@Composable`

```kotlin
fun Float.designVerticalPxToSp(): TextUnit
```

### `designVerticalPxToDp` (fun)

Annotations: `@Composable`

```kotlin
fun Float.designVerticalPxToDp(): Dp
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightIcon.kt

Package `com.thelightphone.sdk.ui`

### `LightSurfaceScheme` (class)

```kotlin
enum class LightSurfaceScheme
```

Matches LightOS theme behavior: icons are colored according to [LightThemeTokens.colors.content].

### `LightIcon` (fun)

Annotations: `@Composable`

```kotlin
fun LightIcon(
    icon: LightIconConfiguration,
    modifier: Modifier = Modifier,
    width: Float = DEFAULT_SIZE,
    height: Float = DEFAULT_SIZE,
    size: Float? = null,
    contentDescription: String? = icon.name,
)
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightIcons.kt

Package `com.thelightphone.sdk.ui`

### `LightIconConfiguration` (class)

```kotlin
sealed class LightIconConfiguration(
    val name: String,
    val drawableResource: Int,
)
```

### `LightIcons` (object)

```kotlin
object LightIcons
```

#### `LightIcons.ACCEPT` (object)

```kotlin
object ACCEPT : LightIconConfiguration(
    name = "confirm",
    drawableResource = R.drawable.ic_accept_white,
)
```

#### `LightIcons.ADD` (object)

```kotlin
object ADD : LightIconConfiguration(
    name = "Add",
    drawableResource = R.drawable.ic_add_white,
)
```

#### `LightIcons.AIRPLANE` (object)

```kotlin
object AIRPLANE : LightIconConfiguration(
    name = "airplane",
    drawableResource = R.drawable.ic_airplane_white,
)
```

#### `LightIcons.ALARM` (object)

```kotlin
object ALARM : LightIconConfiguration(
    name = "alarm",
    drawableResource = R.drawable.ic_alarm_white,
)
```

#### `LightIcons.ARROW_DOWN` (object)

```kotlin
object ARROW_DOWN : LightIconConfiguration(
    name = "arrow pointing down",
    drawableResource = R.drawable.ic_arrow_down_white,
)
```

#### `LightIcons.AUDIO_MESSAGE` (object)

```kotlin
object AUDIO_MESSAGE : LightIconConfiguration(
    name = "audio message",
    drawableResource = R.drawable.ic_audio_message_white,
)
```

#### `LightIcons.BACK` (object)

```kotlin
object BACK : LightIconConfiguration(
    name = "back",
    drawableResource = R.drawable.ic_back_white,
)
```

#### `LightIcons.BATTERY_ERROR` (object)

```kotlin
object BATTERY_ERROR : LightIconConfiguration(
    name = "battery empty",
    drawableResource = R.drawable.ic_battery_error_white,
)
```

#### `LightIcons.BATTERY_EMPTY` (object)

```kotlin
object BATTERY_EMPTY : LightIconConfiguration(
    name = "battery empty",
    drawableResource = R.drawable.ic_battery_empty_white,
)
```

#### `LightIcons.BATTERY_ONE_QUARTER` (object)

```kotlin
object BATTERY_ONE_QUARTER : LightIconConfiguration(
    name = "battery one quarter full",
    drawableResource = R.drawable.ic_battery_one_quarter_white,
)
```

#### `LightIcons.BATTERY_HALF` (object)

```kotlin
object BATTERY_HALF : LightIconConfiguration(
    name = "battery half full",
    drawableResource = R.drawable.ic_battery_half_white,
)
```

#### `LightIcons.BATTERY_THREE_QUARTERS` (object)

```kotlin
object BATTERY_THREE_QUARTERS : LightIconConfiguration(
    name = "battery three quarters full",
    drawableResource = R.drawable.ic_battery_three_quarters_white,
)
```

#### `LightIcons.BATTERY_FULL` (object)

```kotlin
object BATTERY_FULL : LightIconConfiguration(
    name = "full battery",
    drawableResource = R.drawable.ic_battery_full_white,
)
```

#### `LightIcons.BATTERY_ALMOST_FULL` (object)

```kotlin
object BATTERY_ALMOST_FULL : LightIconConfiguration(
    name = "almost full battery",
    drawableResource = R.drawable.ic_battery_almost_full_white,
)
```

#### `LightIcons.BATTERY_CHARGING` (object)

```kotlin
object BATTERY_CHARGING : LightIconConfiguration(
    name = "battery charging",
    drawableResource = R.drawable.ic_battery_charging_white,
)
```

#### `LightIcons.BLUETOOTH` (object)

```kotlin
object BLUETOOTH : LightIconConfiguration(
    name = "bluetooth",
    drawableResource = R.drawable.ic_bluetooth_white,
)
```

#### `LightIcons.CALL` (object)

```kotlin
object CALL : LightIconConfiguration(
    name = "call",
    drawableResource = R.drawable.ic_call_white,
)
```

#### `LightIcons.CALL_MISSED` (object)

```kotlin
object CALL_MISSED : LightIconConfiguration(
    name = "mute",
    drawableResource = R.drawable.ic_missed_call_white,
)
```

#### `LightIcons.CAMERA_BRIGHTNESS` (object)

```kotlin
object CAMERA_BRIGHTNESS : LightIconConfiguration(
    name = "camera brightness",
    drawableResource = R.drawable.ic_camera_brightness,
)
```

#### `LightIcons.CAMERA` (object)

```kotlin
object CAMERA : LightIconConfiguration(
    name = "camera",
    drawableResource = R.drawable.ic_camera,
)
```

#### `LightIcons.CAMERA_FLASH_ON` (object)

```kotlin
object CAMERA_FLASH_ON : LightIconConfiguration(
    name = "camera flash on",
    drawableResource = R.drawable.ic_camera_flash_on,
)
```

#### `LightIcons.CAMERA_FLASH_OFF` (object)

```kotlin
object CAMERA_FLASH_OFF : LightIconConfiguration(
    name = "camera flash off",
    drawableResource = R.drawable.ic_camera_flash_off,
)
```

#### `LightIcons.CAMERA_FLASH_AUTO` (object)

```kotlin
object CAMERA_FLASH_AUTO : LightIconConfiguration(
    name = "camera flash auto",
    drawableResource = R.drawable.ic_camera_flash_auto,
)
```

#### `LightIcons.CAMERA_LANDSCAPE` (object)

```kotlin
object CAMERA_LANDSCAPE : LightIconConfiguration(
    name = "camera landscape",
    drawableResource = R.drawable.ic_camera_landscape,
)
```

#### `LightIcons.CAMERA_SETTINGS` (object)

```kotlin
object CAMERA_SETTINGS : LightIconConfiguration(
    name = "camera settings",
    drawableResource = R.drawable.ic_camera_settings,
)
```

#### `LightIcons.CAMERA_RECORDING` (object)

```kotlin
object CAMERA_RECORDING : LightIconConfiguration(
    name = "camera recording",
    drawableResource = R.drawable.ic_camera_recording,
)
```

#### `LightIcons.CAMERA_FOCUS_LOCKING` (object)

```kotlin
object CAMERA_FOCUS_LOCKING : LightIconConfiguration(
    name = "camera focus locking",
    drawableResource = R.drawable.ic_camera_focus_locking,
)
```

#### `LightIcons.CAMERA_FOCUS_LOCKED` (object)

```kotlin
object CAMERA_FOCUS_LOCKED : LightIconConfiguration(
    name = "camera focus locked",
    drawableResource = R.drawable.ic_camera_focus_locked,
)
```

#### `LightIcons.CE_MARK` (object)

```kotlin
object CE_MARK : LightIconConfiguration(
    name = "ce mark",
    drawableResource = R.drawable.ic_ce_mark_white,
)
```

#### `LightIcons.CIRCLE` (object)

```kotlin
object CIRCLE : LightIconConfiguration(
    name = "circle",
    drawableResource = R.drawable.ic_circle_white,
)
```

#### `LightIcons.CLOSE` (object)

```kotlin
object CLOSE : LightIconConfiguration(
    name = "close",
    drawableResource = R.drawable.ic_close_white,
)
```

#### `LightIcons.COMPOSE_MESSAGE` (object)

```kotlin
object COMPOSE_MESSAGE : LightIconConfiguration(
    name = "compose message",
    drawableResource = R.drawable.ic_compose_white,
)
```

#### `LightIcons.PENCIL` (object)

```kotlin
object PENCIL : LightIconConfiguration(
    name = "pencil",
    drawableResource = R.drawable.ic_pencil_white,
)
```

#### `LightIcons.DELETE` (object)

```kotlin
object DELETE : LightIconConfiguration(
    name = "delete",
    drawableResource = R.drawable.ic_delete_white,
)
```

#### `LightIcons.DENY` (object)

```kotlin
object DENY : LightIconConfiguration(
    name = "deny",
    drawableResource = R.drawable.ic_deny_white,
)
```

#### `LightIcons.DIALPAD` (object)

```kotlin
object DIALPAD : LightIconConfiguration(
    name = "dialpad",
    drawableResource = R.drawable.ic_dialpad_white,
)
```

#### `LightIcons.DIRECTIONS_ARRIVAL` (object)

```kotlin
object DIRECTIONS_ARRIVAL : LightIconConfiguration(
    name = "arrival",
    drawableResource = R.drawable.ic_directions_arrival_white,
)
```

#### `LightIcons.DIRECTIONS_LEFT` (object)

```kotlin
object DIRECTIONS_LEFT : LightIconConfiguration(
    name = "left turn",
    drawableResource = R.drawable.ic_directions_left_white,
)
```

#### `LightIcons.DIRECTIONS_RIGHT` (object)

```kotlin
object DIRECTIONS_RIGHT : LightIconConfiguration(
    name = "right turn",
    drawableResource = R.drawable.ic_directions_right_white,
)
```

#### `LightIcons.DIRECTIONS_SLIGHT_LEFT` (object)

```kotlin
object DIRECTIONS_SLIGHT_LEFT : LightIconConfiguration(
    name = "slight left turn",
    drawableResource = R.drawable.ic_directions_slight_left_white,
)
```

#### `LightIcons.DIRECTIONS_SLIGHT_RIGHT` (object)

```kotlin
object DIRECTIONS_SLIGHT_RIGHT : LightIconConfiguration(
    name = "slight right turn",
    drawableResource = R.drawable.ic_directions_slight_right_white,
)
```

#### `LightIcons.DIRECTIONS_MIDDLE_FORK` (object)

```kotlin
object DIRECTIONS_MIDDLE_FORK : LightIconConfiguration(
    name = "middle fork",
    drawableResource = R.drawable.ic_directions_middle_fork_white,
)
```

#### `LightIcons.DIRECTIONS_STRAIGHT` (object)

```kotlin
object DIRECTIONS_STRAIGHT : LightIconConfiguration(
    name = "continue straight",
    drawableResource = R.drawable.ic_directions_straight_white,
)
```

#### `LightIcons.DIRECTIONS_BUS` (object)

```kotlin
object DIRECTIONS_BUS : LightIconConfiguration(
    name = "bus",
    drawableResource = R.drawable.ic_directions_bus_white,
)
```

#### `LightIcons.DIRECTIONS_SUBWAY` (object)

```kotlin
object DIRECTIONS_SUBWAY : LightIconConfiguration(
    name = "subway",
    drawableResource = R.drawable.ic_directions_subway_white,
)
```

#### `LightIcons.DIRECTIONS_TRAIN` (object)

```kotlin
object DIRECTIONS_TRAIN : LightIconConfiguration(
    name = "train",
    drawableResource = R.drawable.ic_directions_train_white,
)
```

#### `LightIcons.DIRECTIONS_PEDESTRIAN` (object)

```kotlin
object DIRECTIONS_PEDESTRIAN : LightIconConfiguration(
    name = "pedestrian",
    drawableResource = R.drawable.ic_directions_pedestrian_white,
)
```

#### `LightIcons.DIRECTIONS_ROUNDABOUT` (object)

```kotlin
object DIRECTIONS_ROUNDABOUT : LightIconConfiguration(
    name = "roundabout",
    drawableResource = R.drawable.ic_directions_round_about_white,
)
```

#### `LightIcons.DIRECTIONS_U_TURN_RIGHT` (object)

```kotlin
object DIRECTIONS_U_TURN_RIGHT : LightIconConfiguration(
    name = "u turn right",
    drawableResource = R.drawable.ic_directions_uturn_right_white,
)
```

#### `LightIcons.DIRECTIONS_U_TURN_LEFT` (object)

```kotlin
object DIRECTIONS_U_TURN_LEFT : LightIconConfiguration(
    name = "u turn left",
    drawableResource = R.drawable.ic_directions_uturn_left_white,
)
```

#### `LightIcons.DIRECTIONS_FERRY` (object)

```kotlin
object DIRECTIONS_FERRY : LightIconConfiguration(
    name = "ferry",
    drawableResource = R.drawable.ic_directions_ferry_white,
)
```

#### `LightIcons.DOWN` (object)

```kotlin
object DOWN : LightIconConfiguration(
    name = "down",
    drawableResource = R.drawable.ic_down_white,
)
```

#### `LightIcons.EMERGENCY` (object)

```kotlin
object EMERGENCY : LightIconConfiguration(
    name = "emergency",
    drawableResource = R.drawable.ic_emergency_white,
)
```

#### `LightIcons.FCC_MARK` (object)

```kotlin
object FCC_MARK : LightIconConfiguration(
    name = "fcc mark",
    drawableResource = R.drawable.ic_fcc_mark_white,
)
```

#### `LightIcons.LIGHT_LOGO` (object)

```kotlin
object LIGHT_LOGO : LightIconConfiguration(
    name = "light logo",
    drawableResource = R.drawable.ic_light_logo_white,
)
```

#### `LightIcons.FAST_FORWARD` (object)

```kotlin
object FAST_FORWARD : LightIconConfiguration(
    name = "fast-forward",
    drawableResource = R.drawable.ic_fast_forward_white,
)
```

#### `LightIcons.LIST` (object)

```kotlin
object LIST : LightIconConfiguration(
    name = "list",
    drawableResource = R.drawable.ic_list_white,
)
```

#### `LightIcons.LOOP` (object)

```kotlin
object LOOP : LightIconConfiguration(
    name = "loop",
    drawableResource = R.drawable.ic_loop_white,
)
```

#### `LightIcons.MEDIA` (object)

```kotlin
object MEDIA : LightIconConfiguration(
    name = "media",
    drawableResource = R.drawable.ic_media_white,
)
```

#### `LightIcons.MICROPHONE` (object)

```kotlin
object MICROPHONE : LightIconConfiguration(
    name = "microphone",
    drawableResource = R.drawable.ic_microphone_white,
)
```

#### `LightIcons.MUTE` (object)

```kotlin
object MUTE : LightIconConfiguration(
    name = "mute",
    drawableResource = R.drawable.ic_mute_white,
)
```

#### `LightIcons.PAUSE` (object)

```kotlin
object PAUSE : LightIconConfiguration(
    name = "pause",
    drawableResource = R.drawable.ic_pause_white,
)
```

#### `LightIcons.PLAY` (object)

```kotlin
object PLAY : LightIconConfiguration(
    name = "play",
    drawableResource = R.drawable.ic_play_white,
)
```

#### `LightIcons.REWIND` (object)

```kotlin
object REWIND : LightIconConfiguration(
    name = "rewind",
    drawableResource = R.drawable.ic_rewind_white,
)
```

#### `LightIcons.SAVE_TO_ALBUM` (object)

```kotlin
object SAVE_TO_ALBUM : LightIconConfiguration(
    name = "save to album",
    drawableResource = R.drawable.ic_save_to_album,
)
```

#### `LightIcons.SEARCH` (object)

```kotlin
object SEARCH : LightIconConfiguration(
    name = "search",
    drawableResource = R.drawable.ic_search_white,
)
```

#### `LightIcons.SELECT_OFF` (object)

```kotlin
object SELECT_OFF : LightIconConfiguration(
    name = "select off",
    drawableResource = R.drawable.ic_select_off_white,
)
```

#### `LightIcons.SELECT_ON` (object)

```kotlin
object SELECT_ON : LightIconConfiguration(
    name = "select on",
    drawableResource = R.drawable.ic_select_on_white,
)
```

#### `LightIcons.SEND` (object)

```kotlin
object SEND : LightIconConfiguration(
    name = "send",
    drawableResource = R.drawable.ic_send_white,
)
```

#### `LightIcons.SETTINGS` (object)

```kotlin
object SETTINGS : LightIconConfiguration(
    name = "settings",
    drawableResource = R.drawable.ic_settings_white,
)
```

#### `LightIcons.SHUFFLE` (object)

```kotlin
object SHUFFLE : LightIconConfiguration(
    name = "shuffle",
    drawableResource = R.drawable.ic_shuffle_white,
)
```

#### `LightIcons.SIGNAL_1` (object)

```kotlin
object SIGNAL_1 : LightIconConfiguration(
    name = "signal 1 bar",
    drawableResource = R.drawable.ic_signal1_bar_white,
)
```

#### `LightIcons.SIGNAL_2` (object)

```kotlin
object SIGNAL_2 : LightIconConfiguration(
    name = "signal 2 bars",
    drawableResource = R.drawable.ic_signal2_bars_white,
)
```

#### `LightIcons.SIGNAL_3` (object)

```kotlin
object SIGNAL_3 : LightIconConfiguration(
    name = "signal 3 bars",
    drawableResource = R.drawable.ic_signal3_bars_white,
)
```

#### `LightIcons.SIGNAL_4` (object)

```kotlin
object SIGNAL_4 : LightIconConfiguration(
    name = "signal 4 bars",
    drawableResource = R.drawable.ic_signal4_bars_white,
)
```

#### `LightIcons.SIGNAL_NONE` (object)

```kotlin
object SIGNAL_NONE : LightIconConfiguration(
    name = "no signal",
    drawableResource = R.drawable.ic_signal_none_white,
)
```

#### `LightIcons.SPEAKER` (object)

```kotlin
object SPEAKER : LightIconConfiguration(
    name = "speaker",
    drawableResource = R.drawable.ic_speaker_on,
)
```

#### `LightIcons.STAR` (object)

```kotlin
object STAR : LightIconConfiguration(
    name = "star",
    drawableResource = R.drawable.ic_star_white,
)
```

#### `LightIcons.STAR_OUTLINE` (object)

```kotlin
object STAR_OUTLINE : LightIconConfiguration(
    name = "star outline",
    drawableResource = R.drawable.ic_star_outline_white,
)
```

#### `LightIcons.TETHERING` (object)

```kotlin
object TETHERING : LightIconConfiguration(
    name = "tethering enabled",
    drawableResource = R.drawable.ic_tethering_white,
)
```

#### `LightIcons.TOGGLE_STATE_OFF` (object)

```kotlin
object TOGGLE_STATE_OFF : LightIconConfiguration(
    name = "toggle state off",
    drawableResource = R.drawable.ic_toggle_state_off_white,
)
```

#### `LightIcons.TOGGLE_STATE_ON` (object)

```kotlin
object TOGGLE_STATE_ON : LightIconConfiguration(
    name = "toggle state on",
    drawableResource = R.drawable.ic_toggle_state_on_white,
)
```

#### `LightIcons.UP` (object)

```kotlin
object UP : LightIconConfiguration(
    name = "up",
    drawableResource = R.drawable.ic_up_white,
)
```

#### `LightIcons.VOICE_MAIL` (object)

```kotlin
object VOICE_MAIL : LightIconConfiguration(
    name = "voicemail",
    drawableResource = R.drawable.ic_voice_mail_white,
)
```

#### `LightIcons.VOICE_MEMO` (object)

```kotlin
object VOICE_MEMO : LightIconConfiguration(
    name = "voicememo",
    drawableResource = R.drawable.ic_voice_memo_white,
)
```

#### `LightIcons.WEEE_MARK` (object)

```kotlin
object WEEE_MARK : LightIconConfiguration(
    name = "weee mark",
    drawableResource = R.drawable.ic_weee_mark_white,
)
```

#### `LightIcons.WIFI` (object)

```kotlin
object WIFI : LightIconConfiguration(
    name = "wifi",
    drawableResource = R.drawable.ic_wifi_white,
)
```

#### `LightIcons.WIFI_NO_INTERNET` (object)

```kotlin
object WIFI_NO_INTERNET : LightIconConfiguration(
    name = "wifi no internet",
    drawableResource = R.drawable.ic_wifi_no_internet_white,
)
```

#### `LightIcons.LARGE_LIST` (object)

```kotlin
object LARGE_LIST : LightIconConfiguration(
    name = "large list",
    drawableResource = R.drawable.ic_large_list_white,
)
```

#### `LightIcons.DOWNLOADED_ARROW` (object)

```kotlin
object DOWNLOADED_ARROW : LightIconConfiguration(
    name = "downloaded arrow",
    drawableResource = R.drawable.ic_downloaded_arrow_white,
)
```

#### `LightIcons.DOWNLOAD_ARROW` (object)

```kotlin
object DOWNLOAD_ARROW : LightIconConfiguration(
    name = "download arrow",
    drawableResource = R.drawable.ic_download_arrow_white,
)
```

#### `LightIcons.SKIP_BACKWARD_FIFTEEN` (object)

```kotlin
object SKIP_BACKWARD_FIFTEEN : LightIconConfiguration(
    name = "skip backward fifteen",
    drawableResource = R.drawable.ic_skip_backward_fifteen_white,
)
```

#### `LightIcons.SKIP_FORWARD_FIFTEEN` (object)

```kotlin
object SKIP_FORWARD_FIFTEEN : LightIconConfiguration(
    name = "skip forward fifteen",
    drawableResource = R.drawable.ic_skip_forward_fifteen_white,
)
```

#### `LightIcons.REFRESH` (object)

```kotlin
object REFRESH : LightIconConfiguration(
    name = "refresh",
    drawableResource = R.drawable.ic_refresh_white,
)
```

#### `LightIcons.MAP` (object)

```kotlin
object MAP : LightIconConfiguration(
    name = "map",
    drawableResource = R.drawable.ic_map_white,
)
```

#### `LightIcons.CROSSHAIR` (object)

```kotlin
object CROSSHAIR : LightIconConfiguration(
    name = "crosshair",
    drawableResource = R.drawable.ic_crosshair_white,
)
```

#### `LightIcons.ARROW_RIGHT` (object)

```kotlin
object ARROW_RIGHT : LightIconConfiguration(
    name = "arrow right",
    drawableResource = R.drawable.ic_arrow_right_white,
)
```

#### `LightIcons.STOP` (object)

```kotlin
object STOP : LightIconConfiguration(
    name = "stop",
    drawableResource = R.drawable.ic_stop_white,
)
```

#### `LightIcons.CONTACTS` (object)

```kotlin
object CONTACTS : LightIconConfiguration(
    name = "contacts",
    drawableResource = R.drawable.ic_contacts_white,
)
```

#### `LightIcons.REVERSE_ORDER` (object)

```kotlin
object REVERSE_ORDER : LightIconConfiguration(
    name = "reverse order",
    drawableResource = R.drawable.ic_reverse_order_white,
)
```

#### `LightIcons.ELLIPSES` (object)

```kotlin
object ELLIPSES : LightIconConfiguration(
    name = "ellipses",
    drawableResource = R.drawable.ic_ellipse_white,
)
```

#### `LightIcons.SPACER` (object)

```kotlin
object SPACER : LightIconConfiguration(
    name = "spacer",
    drawableResource = R.drawable.ic_spacer,
)
```

#### `LightIcons.TRASH` (object)

```kotlin
object TRASH : LightIconConfiguration(
    name = "trash",
    drawableResource = R.drawable.ic_trash,
)
```

#### `LightIcons.SPEAKER_ON` (object)

```kotlin
object SPEAKER_ON : LightIconConfiguration(
    name = "speaker on",
    drawableResource = R.drawable.ic_speaker_on,
)
```

#### `LightIcons.SPEAKER_MUTED` (object)

```kotlin
object SPEAKER_MUTED : LightIconConfiguration(
    name = "speaker muted",
    drawableResource = R.drawable.ic_speaker_muted,
)
```

#### `LightIcons.ROTATE` (object)

```kotlin
object ROTATE : LightIconConfiguration(
    name = "rotate",
    drawableResource = R.drawable.ic_rotate_white,
)
```

#### `LightIcons.allEntries` (val)

```kotlin
val allEntries: List<Pair<String, LightIconConfiguration>> by lazy
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightKeyHandler.kt

Package `com.thelightphone.sdk.ui`

### `LightKeyHandler` (interface)

```kotlin
interface LightKeyHandler
```

#### `LightKeyHandler.onKeyDown` (fun)

```kotlin
fun onKeyDown(keyCode: Int, event: KeyEvent): Boolean
```

#### `LightKeyHandler.onKeyUp` (fun)

```kotlin
fun onKeyUp(keyCode: Int, event: KeyEvent): Boolean
```

#### `LightKeyHandler.onKeyMultiple` (fun)

```kotlin
fun onKeyMultiple(
    keyCode: Int,
    repeatCount: Int,
    event: KeyEvent
): Boolean
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightModalManager.kt

Package `com.thelightphone.sdk.ui`

### `LightModal` (interface)

```kotlin
interface LightModal
```

A transient overlay drawn on top of the current screen..
Implementations own their own appearance

#### `LightModal.Content` (fun)

Annotations: `@Composable`

```kotlin
fun Content()
```

#### `LightModal.onExpired` (val)

```kotlin
val onExpired: () -> Unit
```

#### `LightModal.dismiss` (fun)

```kotlin
fun dismiss()
```

Signal that this modal was manually dismissed (e.g. user navigated away, button pressed).
The manager will clear the modal immediately without invoking [onExpired].

#### `LightModal.awaitDismiss` (fun)

```kotlin
suspend fun awaitDismiss()
```

Called by the manager to race this modal's manual dismissal against the timeout.
Should suspend until [dismiss] is called.

### `LightModalManager` (object)

```kotlin
object LightModalManager
```

Show/dismiss transient modal overlays

At most one modal is active at a time, showing a new one immediately replaces the
current one. The active modal auto-dismisses after [DEFAULT_DURATION] unless it is
replaced first.

#### `LightModalManager.DEFAULT_DURATION` (val)

```kotlin
val DEFAULT_DURATION: Duration
```

#### `LightModalManager.activeModal` (val)

```kotlin
val activeModal: StateFlow<LightModal?>
```

#### `LightModalManager.show` (fun)

Annotations: `@Synchronized`

```kotlin
fun show(modal: LightModal, duration: Duration = DEFAULT_DURATION)
```

 Show [modal] over the UI, replacing any current modal and restarting the dismiss timer.

#### `LightModalManager.dismiss` (fun)

Annotations: `@Synchronized`

```kotlin
fun dismiss()
```

 Immediately dismiss the active modal, if any.

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightNfcTapReader.kt

Package `com.thelightphone.sdk.ui`

### `LightNfcTapState` (class)

```kotlin
enum class LightNfcTapState
```

### `LightNfcTapReader` (fun)

Annotations: `@Composable`

```kotlin
fun LightNfcTapReader(
    state: LightNfcTapState,
    onBack: () -> Unit,
    modifier: Modifier = Modifier,
    title: String = DEFAULT_TITLE,
    prompt: String = DEFAULT_PROMPT,
)
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightProgressBar.kt

Package `com.thelightphone.sdk.ui`

### `LightProgressBar` (fun)

Annotations: `@Composable`

```kotlin
fun LightProgressBar(colors: LightColors, progress: Float)
```

### `LightTouchableProgressBar` (fun)

Annotations: `@Composable`

```kotlin
fun LightTouchableProgressBar(
    colors: LightColors,
    progress: Float,
    onValueChange: (Float) -> Unit,
    modifier: Modifier = Modifier,
)
```

### `LightProgressBarPreview` (fun)

Annotations: `@Preview(widthDp = 1080 / 3, heightDp = 1240 / 3, showBackground = true)`, `@Composable`

```kotlin
fun LightProgressBarPreview()
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightScrollView.kt

Package `com.thelightphone.sdk.ui`

### `LightScrollBarPosition` (class)

```kotlin
enum class LightScrollBarPosition
```

### `scrollBarGutterUnits` (fun)

```kotlin
fun scrollBarGutterUnits(position: LightScrollBarPosition): Float
```

### `scrollViewContentWidthUnits` (fun)

```kotlin
fun scrollViewContentWidthUnits(totalWidthUnits: Float, position: LightScrollBarPosition): Float
```

### `LightScrollView` (fun)

Annotations: `@Composable`

```kotlin
fun LightScrollView(
    modifier: Modifier = Modifier,
    scrollBarPosition: LightScrollBarPosition = LightScrollBarPosition.Outside,
    scrollState: ScrollState = rememberScrollState(),
    content: @Composable ColumnScope.() -> Unit,
)
```

### `LightLazyScrollView` (fun)

Annotations: `@Composable`

```kotlin
fun LightLazyScrollView(
    modifier: Modifier = Modifier,
    scrollBarPosition: LightScrollBarPosition = LightScrollBarPosition.Outside,
    listState: LazyListState = rememberLazyListState(),
    uniformItemHeightGridUnits: Float,
    content: LazyListScope.() -> Unit,
)
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightText.kt

Package `com.thelightphone.sdk.ui`

### `LightTextVariant` (class)

```kotlin
enum class LightTextVariant
```

UIText equivalent for the Light SDK

- variant-based typography
- primary/secondary (lighten) color
- optional underline + alignment

### `LightText` (fun)

Annotations: `@Composable`

```kotlin
fun LightText(
    text: String,
    variant: LightTextVariant,
    modifier: Modifier = Modifier,
    align: TextAlign? = null,
    lighten: Boolean = false,
    underline: Boolean = false,
    strikethrough: Boolean = false,
    monospace: Boolean = false,
    maxLines: Int = Int.MAX_VALUE,
    overflow: TextOverflow = TextOverflow.Clip,
    lineHeight: TextUnit = TextUnit.Unspecified,
    color: Color? = null,
)
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightTextField.kt

Package `com.thelightphone.sdk.ui`

### `LightTextFieldUnderlineStyle` (class)

Annotations: `@Immutable`

```kotlin
data class LightTextFieldUnderlineStyle(
    val widthFraction: Float? = null,
    val thickness: Dp? = null,
    val color: Color? = null,
)
```

Configuration options for the underline in [LightTextField].
Properties left `null` will fall back to default SDK values.

### `LightTextField` (fun)

Annotations: `@Composable`

```kotlin
fun LightTextField(
    label: String,
    value: String,
    placeholder: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    labelModifier: Modifier? = null,
    underlineStyleOverrides: LightTextFieldUnderlineStyle? = null,
)
```

Read-only field used in conjunction with LightTextInputEditor to show a value that can be edited by tapping and opening the editor
See Directions tool in LightOS for an example of this pattern in use

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightTextInputEditor.kt

Package `com.thelightphone.sdk.ui`

### `LightTextInputEditor` (fun)

Annotations: `@Composable`

```kotlin
fun LightTextInputEditor(
    title: String,
    state: TextFieldState,
    onSubmit: (CharSequence) -> Unit,
    onBack: () -> Unit,
    keyboardOptionsFlow: StateFlow<KeyboardOptions>,
    modifier: Modifier = Modifier,
    submitLabel: String = "SUBMIT",
    submitIcon: LightIconConfiguration? = null,
    leftBottomBarItem: LightBottomBarItem? = null,
    rightBottomBarItem: LightBottomBarItem? = null,
    showBackButton: Boolean = true,
    singleLine: Boolean = false,
    autoCapitalize: Boolean = true,
    password: Boolean = false,
    editorKey: Any = remember { Any() },
)
```

Full-screen text entry. Opens the external keyboard app when there is one (see
[LocalExternalTextEntry]), showing the same title and buttons: its submit and bottom bar items
act as they would here, and back (or cancelling) goes back unless [showBackButton] is false.
Otherwise, or if a bottom bar item is a [LightBarButton.Icon] the keyboard app can't show, uses
the embedded LP3 keyboard.

[autoCapitalize] capitalizes the start of each sentence, including the first character. A
[password] is never capitalized, is single line, shown as dots, and can't be selected or copied.

### `LightTextEntryActionIds` (object)

```kotlin
object LightTextEntryActionIds
```

 ids of the actions in a [lightTextEntryRequest], which the keyboard app reports the user finished with

#### `LightTextEntryActionIds.SUBMIT` (val)

```kotlin
const val SUBMIT
```

#### `LightTextEntryActionIds.LEFT` (val)

```kotlin
const val LEFT
```

#### `LightTextEntryActionIds.RIGHT` (val)

```kotlin
const val RIGHT
```

### `lightTextEntryRequest` (fun)

```kotlin
fun lightTextEntryRequest(
    context: Context,
    title: String,
    singleLine: Boolean,
    showBackButton: Boolean,
    submitLabel: String,
    submitIcon: LightIconConfiguration?,
    leftBottomBarItem: LightBottomBarItem?,
    rightBottomBarItem: LightBottomBarItem?,
    autoCapitalize: Boolean,
    password: Boolean,
): TextEntryRequest?
```

the keyboard app's version of [LightTextInputEditor] with these options, or null if it can't
show it: a [LightBarButton.Icon] is a painter, which can't be handed to another app

### `LightTextInputEditor` (fun)

Annotations: `@Composable`

```kotlin
fun LightTextInputEditor(
    title: String,
    state: TextFieldState,
    onSubmit: (CharSequence) -> Unit,
    onBack: () -> Unit,
    viewModel: Lp3KeyboardViewModel<*>,
    modifier: Modifier = Modifier,
    submitLabel: String = "SUBMIT",
    submitIcon: LightIconConfiguration? = null,
    leftBottomBarItem: LightBottomBarItem? = null,
    rightBottomBarItem: LightBottomBarItem? = null,
    showBackButton: Boolean = true,
    singleLine: Boolean = false,
    password: Boolean = false,
)
```

Full-screen text entry matching LightOS `DisplayWithKeyboardPortrait`

- Top bar with back button + title
- Remaining space shows underlined heading-style input (top-aligned)
- Embedded LP3 keyboard, and [LightBottomBar] below it

A [password] is single line, shown as dots, and can't be selected or copied.

### `Companion` (object)

```kotlin
object : ViewModelProvider.Factory
```

### `defaultKeyboardOptions` (fun)

```kotlin
fun defaultKeyboardOptions()
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightTheme.kt

Package `com.thelightphone.sdk.ui`

### `inferredSurfaceScheme` (fun)

```kotlin
fun LightColors.inferredSurfaceScheme(): LightSurfaceScheme
```

### `LightColors` (class)

Annotations: `@Immutable`

```kotlin
data class LightColors(
    val background: Color,
    val content: Color,
    val contentSecondary: Color,
)
```

### `LightTypography` (class)

Annotations: `@Immutable`

```kotlin
data class LightTypography(
    val title: TextStyle,
    val subtitle: TextStyle,
    val heading: TextStyle,
    val subheading: TextStyle,
    val copy: TextStyle,
    val button: TextStyle,
    val paragraph: TextStyle,
    val paragraphWide: TextStyle,
    val detail: TextStyle,
    val fine: TextStyle,
    val superfine: TextStyle,
    val micro: TextStyle,
)
```

### `LightThemeColors` (object)

```kotlin
object LightThemeColors
```

#### `LightThemeColors.Dark` (val)

```kotlin
val Dark
```

#### `LightThemeColors.Light` (val)

```kotlin
val Light
```

### `rememberLightTypography` (fun)

Annotations: `@Composable`

```kotlin
fun rememberLightTypography(): LightTypography
```

### `LocalLightColors` (val)

```kotlin
val LocalLightColors
```

### `LocalLightTypography` (val)

```kotlin
val LocalLightTypography
```

### `LocalLightSurfaceScheme` (val)

```kotlin
val LocalLightSurfaceScheme
```

### `LightThemeTokens` (object)

```kotlin
object LightThemeTokens
```

#### `LightThemeTokens.colors` (val)

```kotlin
val colors: LightColors
```

#### `LightThemeTokens.typography` (val)

```kotlin
val typography: LightTypography
```

#### `LightThemeTokens.surfaceScheme` (val)

```kotlin
val surfaceScheme: LightSurfaceScheme
```

### `LightTheme` (fun)

Annotations: `@Composable`

```kotlin
fun LightTheme(
    colors: LightColors = DefaultColors,
    typography: LightTypography = rememberLightTypography(),
    surfaceScheme: LightSurfaceScheme = colors.inferredSurfaceScheme(),
    content: @Composable () -> Unit,
)
```

### `LightColorsPreviewProvider` (class)

```kotlin
class LightColorsPreviewProvider : PreviewParameterProvider<LightColors>
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightThemeController.kt

Package `com.thelightphone.sdk.ui`

### `LightThemeController` (object)

```kotlin
object LightThemeController
```

App-wide theme state for Light SDK tools.

Wrap your tool UI in [LightTheme] and read [colors] so all screens share the same palette.

#### `LightThemeController.colors` (val)

```kotlin
val colors: StateFlow<LightColors>
```

#### `LightThemeController.setDarkTheme` (fun)

```kotlin
fun setDarkTheme()
```

#### `LightThemeController.setLightTheme` (fun)

```kotlin
fun setLightTheme()
```

#### `LightThemeController.toggle` (fun)

```kotlin
fun toggle()
```

#### `LightThemeController.isDarkTheme` (val)

```kotlin
val isDarkTheme: Boolean
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/LightTopBar.kt

Package `com.thelightphone.sdk.ui`

### `LightTopBarCenter` (interface)

```kotlin
sealed interface LightTopBarCenter
```

#### `LightTopBarCenter.onClick` (val)

```kotlin
val onClick: (() -> Unit)?
```

#### `LightTopBarCenter.Text` (class)

```kotlin
data class Text(
    val text: String,
    override val onClick: (() -> Unit)? = null,
) : LightTopBarCenter
```

#### `LightTopBarCenter.TwoLineDetail` (class)

```kotlin
data class TwoLineDetail(
    val line1: String,
    val line2: String,
    override val onClick: (() -> Unit)? = null,
) : LightTopBarCenter
```

### `LightTopBar` (fun)

Annotations: `@Composable`

```kotlin
fun LightTopBar(
    leftButton: LightTopBarButton? = null,
    center: LightTopBarCenter? = null,
    rightButton: LightTopBarButton? = null,
    modifier: Modifier = Modifier,
)
```

## sdk/ui/src/main/kotlin/com/thelightphone/sdk/ui/keyboard/LightEmbeddedLp3Keyboard.kt

Package `com.thelightphone.sdk.ui.keyboard`

### `LightEmbeddedLp3Keyboard` (fun)

Annotations: `@Composable`

```kotlin
fun LightEmbeddedLp3Keyboard(
    viewModel: Lp3KeyboardViewModel<*>,
    additionalBottomHeight: Dp = 0.dp,
    bottomBar: (@Composable () -> Unit)? = null,
    onOverlayDismissed: (() -> Unit)? = null,
    overlay: (@Composable () -> Unit)? = null,
)
```
