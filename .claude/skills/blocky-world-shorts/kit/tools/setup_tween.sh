#!/bin/bash
# In-between image model for tween.py (RIFE, MIT licence, 12 MB). Needs VoiceStudio's Python (torch).
[ -s /opt/rife/flownet.safetensors ] && exit 0
mkdir -p /opt/rife && for f in flownet.safetensors LICENSE; do curl -fsSL -m 120 -o /opt/rife/$f https://huggingface.co/TensorForger/RIFE-safetensors/resolve/main/$f || exit 1; done
