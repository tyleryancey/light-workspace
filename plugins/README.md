# plugins

Sources for plugins published by uploading them to the claude.ai account. From there they reach claude.ai, the desktop app, Cowork and Claude Code, where each loads as `<name>@synced`.

These are not symlinked into `~/.claude/skills` the way `skills/` is, and must not be moved under `skills/` (where `install-skills.sh` would link them). The upload already reaches Claude Code, so a second copy would load beside it and drift.

## Changing one

1. Edit the files here and commit. Don't edit `~/.claude/plugins/synced/`. It is a cache that the sync overwrites, and the sync never writes back to the account.
2. Zip the plugin so that the zip holds a single top-level `<name>/` folder:
   `cd plugins && zip -qrX /tmp/<name>.zip <name> -x '*.DS_Store'`
3. Upload it at claude.ai/customize/plugins → Add → Upload plugin, over the existing plugin. Don't delete it first, because a re-upload keeps the plugin's id and bumps its version.
4. Start a new Claude Code session and check `~/.claude/plugins/synced/*/manifest.json`. There should be one entry for the plugin, with its id unchanged and its version one higher.

## light-sdk-reference

Everything under `references/` is generated, so regenerate it rather than editing it by hand. First check out the SDK commit you want (`references/VERSION` records the last one used), then run:

    python3 plugins/light-sdk-reference/skills/light-sdk-reference/scripts/generate.py /path/to/light-sdk

The output is deterministic, so `git diff` afterwards shows exactly what changed in the SDK.
