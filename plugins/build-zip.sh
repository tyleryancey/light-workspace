#!/usr/bin/env bash
# Check a plugin against the copy that is live, then build the zip to upload.
#
# An upload replaces the whole plugin, so anything live that isn't in the source
# is lost. The check is whether the live files match some commit in this branch's
# history. If they do, the source already had everything that's live. If not,
# somebody uploaded text this source never had: merge it in first.
#
# "Live" means the copy Claude Code last synced. An upload made since then
# doesn't show, so the sync time is printed.
#
# The zip is built from HEAD, so what gets uploaded is always a commit.
#
# Usage: plugins/build-zip.sh [--replace-live] <name>
#   --replace-live   build even though live has text this source never had
#
# Exit status: 0 zip built, or nothing to upload; 1 stopped by a check; 2 usage.
set -euo pipefail

usage() { echo "usage: plugins/build-zip.sh [--replace-live] <name>" >&2; exit 2; }
stop() { echo "STOP: $*" >&2; exit 1; }

REPLACE="" NAME=""
for arg in "$@"; do
  case "$arg" in
    --replace-live) REPLACE=1 ;;
    -*) usage ;;
    *) [ -z "$NAME" ] || usage; NAME="$arg" ;;
  esac
done
case "$NAME" in ""|*/*|.*) usage ;; esac

cd "$(dirname "$0")/.."
SRC="plugins/$NAME"
OUT="plugins/dist/$NAME.zip"
SYNCED="${SYNCED_PLUGINS:-$HOME/.claude/plugins/synced}"

TMP=$(mktemp -d "${TMPDIR:-/tmp}/build-zip.XXXXXX")
trap 'rm -rf "$TMP"' EXIT

json_field() { python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1])).get(sys.argv[2]) or "")' "$1" "$2"; }

# --- the source ---------------------------------------------------------------
[ -f "$SRC/.claude-plugin/plugin.json" ] || stop "no plugin at $SRC"
[ -z "$(git status --porcelain -- "$SRC")" ] || stop "$SRC has uncommitted changes; commit them first"

mkdir "$TMP/src"
git archive HEAD "$SRC" | tar -x -C "$TMP/src"
NEW="$TMP/src/$SRC"

[ "$(json_field "$NEW/.claude-plugin/plugin.json" name)" = "$NAME" ] || stop "plugin.json's name isn't $NAME"
VERSION=$(json_field "$NEW/.claude-plugin/plugin.json" version)
echo "$VERSION" | grep -qE '^[0-9]+\.[0-9]+\.[0-9]+$' || stop "plugin.json needs a major.minor.patch version, has '$VERSION'"

# --- the live copy ------------------------------------------------------------
# An update lands beside the old copy as <name>~g<generation>, and the old one
# stays until no session uses it, so take the folder from the manifest.
set -- "$SYNCED"/*/manifest.json
[ -f "$1" ] || stop "no synced manifest under $SYNCED"
[ $# -eq 1 ] || stop "expected one synced manifest under $SYNCED, found $#"
MANIFEST="$1"

LIVE_INFO=$(python3 -I - "$MANIFEST" "$NAME" <<'EOF'
import json, sys
found = [p for p in json.load(open(sys.argv[1]))["plugins"]
         if p["name"] == sys.argv[2] and p.get("marketplaceKind") == "account_uploads"]
if len(found) != 1:
    sys.exit(f"STOP: expected one uploaded {sys.argv[2]} in the manifest, found {len(found)}")
p = found[0]
gen = p.get("generation")
print(p["name"] + (f"~g{gen}" if gen else ""), p["version"], p["updatedAt"][:16] + "Z")
EOF
)
read -r LIVE_DIR LIVE_UPLOAD LIVE_DATE <<<"$LIVE_INFO"
LIVE="$(dirname "$MANIFEST")/$LIVE_DIR"
[ -f "$LIVE/.claude-plugin/plugin.json" ] || stop "the manifest points at $LIVE, which isn't there"
LIVE_VERSION=$(json_field "$LIVE/.claude-plugin/plugin.json" version)

echo "source  $NAME $VERSION at $(git rev-parse --short HEAD)"
echo "live    upload $LIVE_UPLOAD of $LIVE_DATE, version ${LIVE_VERSION:-none} ($LIVE_DIR)"
echo "synced  $(date -r "$MANIFEST" '+%Y-%m-%d %H:%M'); if you've uploaded since, start a new session first"
echo

# plugin.json is left out: claude.ai writes its own for a plain skill upload.
EXCLUDE=(-x .claude-plugin -x .in_use -x .DS_Store)

listing_live() {
  (cd "$LIVE" && find . -type f ! -path './.claude-plugin/*' ! -path './.in_use/*' ! -name .DS_Store |
    sed 's|^\./||' | LC_ALL=C sort | while IFS= read -r f; do
      echo "$(git hash-object --no-filters "$f") $f"
    done)
}
listing_commit() {
  git -c core.quotePath=false ls-tree -r "$1:$SRC" 2>/dev/null |
    sed -E 's/^[0-9]+ blob ([0-9a-f]+)	/\1 /' | grep -v ' \.claude-plugin/' | LC_ALL=C sort -k2 || true
}

listing_live > "$TMP/live"
[ -s "$TMP/live" ] || stop "$LIVE has no files to compare"
MATCH=""
for commit in $(git log --format=%h -- "$SRC"); do
  listing_commit "$commit" > "$TMP/commit"
  if cmp -s "$TMP/live" "$TMP/commit"; then MATCH="$commit"; break; fi
done

# Once live has our version, its plugin.json came from here, so compare that too.
same_manifest() {
  python3 -I -c 'import json,sys
new, live = (json.load(open(p)) for p in sys.argv[1:])
sys.exit(any(live.get(k) != new[k] for k in new))' \
    "$NEW/.claude-plugin/plugin.json" "$LIVE/.claude-plugin/plugin.json"
}
SAME=""
diff -r "${EXCLUDE[@]}" "$LIVE" "$NEW" >/dev/null && same_manifest && SAME=1

if [ -n "$SAME" ] && [ "$LIVE_VERSION" = "$VERSION" ]; then
  echo "Live is already $VERSION with the same files. Nothing to upload."
  exit 0
fi
if [ -z "$SAME" ] && [ "$LIVE_VERSION" = "$VERSION" ]; then
  stop "the files differ from live but both say $VERSION; raise the version in plugin.json"
fi

if [ -n "$MATCH" ]; then
  echo "ok      live matches $MATCH, so the source already has everything in it"
else
  echo "Live matches no commit of $SRC on this branch. Going from live (<) to source (>):"
  echo
  diff -r "${EXCLUDE[@]}" "$LIVE" "$NEW" | sed "s|$LIVE|live|g; s|$NEW|source|g" || true
  echo
  [ -n "$REPLACE" ] || stop "merge what's missing into $SRC, or pass --replace-live to drop it"
  echo "ok      replacing it anyway (--replace-live)"
fi

# --- the zip ------------------------------------------------------------------
mkdir -p plugins/dist
rm -f "$OUT"
git archive --format=zip --prefix="$NAME/" -o "$OUT" "HEAD:$SRC"
mkdir "$TMP/zip"
unzip -q "$OUT" -d "$TMP/zip"
diff -r "$TMP/zip/$NAME" "$NEW" >/dev/null || { rm -f "$OUT"; stop "the zip doesn't match HEAD"; }

echo "built   $PWD/$OUT"
echo
echo "Upload it at claude.ai/customize/plugins, Add, Upload plugin, over the existing one."
