#!/usr/bin/env bash
# One-time install of Chatterbox Multilingual V3 (Resemble AI, MIT) for tts_chatterbox.py. Safe to re-run.
# Own venv (~/chatterbox-venv): it pins torch 2.6 / transformers 5.2 and must not clash with whisper/piper.
# Needs pypi.org, github.com and huggingface.co (weights ~3 GB). About 6 GB on disk.
set -e
V="${CHATTERBOX_VENV:-$HOME/chatterbox-venv}"
PIN=ab55923c27757c90cfcc407baa57dc25a7d25217   # last commit (repo archived Aug 2026), has Multilingual V3
[ -x "$V/bin/python" ] || python3 -m venv "$V"
if ! "$V/bin/python" -c "import chatterbox.mtl_tts as m; assert hasattr(m, '_resolve_multilingual_t3_model')" 2>/dev/null; then
  echo "installing chatterbox (torch from PyPI, a few minutes)"
  "$V/bin/pip" install -q --upgrade pip
  "$V/bin/pip" install -q chatterbox-tts                      # deps (PyPI 0.1.7 has no V3)
  "$V/bin/pip" install -q --no-deps --force-reinstall "git+https://github.com/resemble-ai/chatterbox.git@$PIN"
  "$V/bin/pip" install -q "transformers==5.2.0" "setuptools<81" openai-whisper  # perth needs pkg_resources; whisper = sentence check
fi
echo "  ok  chatterbox in $V"
# download the weights now (Xet CDN is often blocked by proxies: plain HTTPS instead)
HF_HUB_DISABLE_XET=1 "$V/bin/python" - <<'EOF'
import warnings; warnings.filterwarnings("ignore")
from huggingface_hub import snapshot_download
snapshot_download("ResembleAI/chatterbox", allow_patterns=["ve.pt", "t3_mtl23ls_v3.safetensors", "s3gen.pt",
                  "grapheme_mtl_merged_expanded_v1.json", "conds.pt", "Cangjie5_TC.json"])
print("  ok  weights ResembleAI/chatterbox (multilingual v3)")
EOF
