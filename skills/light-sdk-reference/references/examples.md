# Examples in the SDK repo

_Generated from `lightphone/light-sdk` @ `24301e943605` (2026-12-11), sdkVersion **0.4.4**. Do not edit by hand: rerun `scripts/generate.py`._

Working tools to clone from. Each lists its Kotlin sources so you can open the closest one.

# Light SDK demo tools

| Module | Package | Description |
|--------|---------|-------------|
| `ui-demo` | `com.thelightphone.uidemo` | UI toolkit gallery: theme, icons, scroll, text input, modal |
| `weather` | `com.thelightphone.weather` | weather tool via Open-Meteo API |
| `authenticator` | `com.thelightphone.authenticator` | 2FA authenticator
| `audio-demo` | `com.thelightphone.audiodemo` | audio SDK showcase: player, recorder, capture, tone

## How to run on device

```bash
./gradlew :examples:ui-demo:installDebug
adb shell am start -n com.thelightphone.uidemo/com.thelightphone.sdk.LightActivity

./gradlew :examples:weather:installDebug
adb shell am start -n com.thelightphone.weather/com.thelightphone.sdk.LightActivity

./gradlew :examples:authenticator:installDebug
adb shell am start -n com.thelightphone.authenticator/com.thelightphone.sdk.LightActivity

./gradlew :examples:audio-demo:installDebug
adb shell am start -n com.thelightphone.audiodemo/com.thelightphone.sdk.LightActivity
```

To run an example on the [LightOS emulator](../docs/system_app), swap the `serverPackage` lines in its `lighttool.toml`. Then build with `-DlightSdk.allowAltServerPackage=true`:

```bash
./gradlew :examples:ui-demo:installDebug -DlightSdk.allowAltServerPackage=true
```

## audio-demo

- `examples/audio-demo/lighttool.toml`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/AudioLibraryRepository.kt`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/CaptureScreen.kt`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/HomeScreen.kt`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/PlayerScreen.kt`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/RecorderScreen.kt`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/RecordingTimeFormat.kt`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/SpectrumAnalyzer.kt`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/ToneScreen.kt`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/ToneSynthesis.kt`
- `examples/audio-demo/src/main/kotlin/com/thelightphone/audiodemo/WavPcmDecoder.kt`
- `examples/audio-demo/src/test/kotlin/com/thelightphone/audiodemo/AudioLibraryRepositoryTest.kt`
- `examples/audio-demo/src/test/kotlin/com/thelightphone/audiodemo/PlayerScreenTest.kt`
- `examples/audio-demo/src/test/kotlin/com/thelightphone/audiodemo/RecorderScreenTest.kt`
- `examples/audio-demo/src/test/kotlin/com/thelightphone/audiodemo/SpectrumAnalyzerTest.kt`
- `examples/audio-demo/src/test/kotlin/com/thelightphone/audiodemo/ToneScreenTest.kt`
- `examples/audio-demo/src/test/kotlin/com/thelightphone/audiodemo/ToneSynthesisTest.kt`
- `examples/audio-demo/src/test/kotlin/com/thelightphone/audiodemo/WavPcmDecoderTest.kt`

## authenticator

- `examples/authenticator/lighttool.toml`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/Account.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/AccountListRow.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/AuthenticatorCodeScreen.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/AuthenticatorConfirmRemoveScreen.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/AuthenticatorHomeScreen.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/AuthenticatorQrScannerScreen.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/AuthenticatorViewModel.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/Base32.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/OtpAuthUriParser.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/StoredAccount.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/TotpAccountDao.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/TotpAccountEntity.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/TotpAccountRepository.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/TotpAlgorithm.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/TotpCodeDisplay.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/TotpDatabase.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/TotpGenerator.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/TotpKeystore.kt`
- `examples/authenticator/src/main/kotlin/com/thelightphone/authenticator/TotpSecretCipher.kt`
- `examples/authenticator/src/test/kotlin/com/thelightphone/authenticator/FormatExpiryCountdownTest.kt`
- `examples/authenticator/src/test/kotlin/com/thelightphone/authenticator/OtpAuthUriParserTest.kt`
- `examples/authenticator/src/test/kotlin/com/thelightphone/authenticator/TotpGeneratorTest.kt`

## tool-manager-demo

- `examples/tool-manager-demo/lighttool.toml`
- `examples/tool-manager-demo/src/main/kotlin/com/thelightphone/toolmanagerdemo/ToolManagerDemoHomeScreen.kt`

## ui-demo

- `examples/ui-demo/lighttool.toml`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoAlertsScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoContactsScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoHomeScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoIconsScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoKeyEventsScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoLocationScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoNotificationsScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoProgressBarScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoQrResultScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoQrScannerScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoScrollScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoSecondScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoTextInputEditorScreen.kt`
- `examples/ui-demo/src/main/kotlin/com/thelightphone/uidemo/UiDemoTextInputScreen.kt`

## weather

- `examples/weather/lighttool.toml`
- `examples/weather/src/main/kotlin/com/thelightphone/weather/WeatherApi.kt`
- `examples/weather/src/main/kotlin/com/thelightphone/weather/WeatherFormatting.kt`
- `examples/weather/src/main/kotlin/com/thelightphone/weather/WeatherHomeScreen.kt`
- `examples/weather/src/main/kotlin/com/thelightphone/weather/WeatherModels.kt`
- `examples/weather/src/main/kotlin/com/thelightphone/weather/WeatherPreferences.kt`
- `examples/weather/src/main/kotlin/com/thelightphone/weather/WeatherViewModel.kt`
- `examples/weather/src/test/kotlin/com/thelightphone/weather/WeatherModelsTest.kt`
