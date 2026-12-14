#!/usr/bin/env bash
# Install the knowledge base to ~/.browser-kg/kg and the browser-kg skill to
# ~/.config/opencode/skills/browser-kg. Delegates to the skill's installer,
# which copies this repo when run from a checkout, or clones it otherwise.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
exec bash "$ROOT/skill/browser-kg/scripts/install.sh" "$@"
