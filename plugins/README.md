# plugins

Sources for plugins published by uploading them to the claude.ai account. From there they reach claude.ai, the desktop app, Cowork and Claude Code, where each loads as `<name>@synced`.

These are not symlinked into `~/.claude/skills` the way `skills/` is, and must not be moved under `skills/` (where `install-skills.sh` would link them). The upload already reaches Claude Code, so a second copy would load beside it and drift.

## Changing one

1. Edit the files here, raise `version` in the plugin's `.claude-plugin/plugin.json`, and commit. Don't edit `~/.claude/plugins/synced/`. It is a cache that the sync overwrites, and the sync never writes back to the account.
2. Run `plugins/build-zip.sh <name>`. It compares the source with the copy that is live, then builds `plugins/dist/<name>.zip` from `HEAD`. It stops if the live copy has text this source never had, because the upload would drop it. Merge that text in first, or pass `--replace-live` if dropping it is what you want.
3. Upload the zip at claude.ai/customize/plugins → Add → Upload plugin, over the existing plugin. Don't delete it first, because a re-upload keeps the plugin's id.
4. Start a new Claude Code session and run the script again. It should say that live is already your version and there is nothing to upload. `claude plugin list` shows the version too.

Two numbers describe a plugin. `version` in `plugin.json` is ours. The one in `~/.claude/plugins/synced/*/manifest.json` is claude.ai's count of uploads, which goes up with each upload and can jump by more than one.

## light-sdk-reference

Everything under `references/` is generated, so regenerate it rather than editing it by hand. First check out the SDK commit you want (`references/VERSION` records the last one used), then run:

    python3 plugins/light-sdk-reference/skills/light-sdk-reference/scripts/generate.py /path/to/light-sdk

The output is deterministic, so `git diff` afterwards shows exactly what changed in the SDK.
