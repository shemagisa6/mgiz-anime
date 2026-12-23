#!/usr/bin/env bash
# One-time setup for the Blocky World kit. Safe to re-run.
set -e
KIT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$KIT"
ok(){ echo "  ok  $1"; }
echo "Blocky World kit: $KIT"
command -v node >/dev/null || { echo "MISSING node (need Node 18+)"; exit 1; }; ok "node $(node -v)"
command -v ffmpeg >/dev/null || { echo "ffmpeg missing: trying to install"; (sudo apt-get install -y ffmpeg || apt-get install -y ffmpeg || brew install ffmpeg || winget install ffmpeg) ; }
command -v ffmpeg >/dev/null && ok "ffmpeg"
# playwright: render.mjs uses a local or a global install; the skill folder itself may be read-only
if ! node -e "require('playwright')" 2>/dev/null && ! node -e "require(require('path').join(require('child_process').execSync('npm root -g').toString().trim(),'playwright'))" 2>/dev/null; then
  echo "installing playwright (global)"; npm i -g playwright >/dev/null
fi
PW="$(npm root -g)/playwright"
node -e "const p=require(require('fs').existsSync('$PW')?'$PW':'playwright');p.chromium.launch().then(b=>b.close()).then(()=>process.exit(0)).catch(e=>{console.error(e.message);process.exit(1)})" 2>/dev/null || {
  echo "installing chromium for playwright"; npx -y playwright install chromium; }
ok "playwright + chromium"
python3 -c "import numpy" 2>/dev/null || pip install -q numpy
ok "python3 + numpy"
python3 -c "import whisper" 2>/dev/null || { echo "installing openai-whisper (word timing)"; pip install -q openai-whisper || echo "WARN: whisper not installed; align.py will need it"; }
python3 -c "import whisper" 2>/dev/null && ok "whisper"

echo "setup done"
