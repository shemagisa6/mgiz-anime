#!/usr/bin/env bash
# One-time install of VoiceStudio (VoxCPM2, Apache-2.0) for tts_voicestudio.py. Safe to re-run. About 9.5 GB, in /opt/voicestudio.
# Needs github.com, pypi.org, huggingface.co, download.pytorch.org, download-r2.pytorch.org.
set -e
mkdir -p /usr/local/bin
cat > /usr/local/bin/voicestudio <<'EOF'
#!/bin/bash
# voicestudio up | say "text" out.wav ["voice description or profile id"] | stop
set -e
H=${VS_HOME:-/opt/voicestudio}; P=${VS_PORT:-3900}; W=$H/models/VoxCPM2; A=http://127.0.0.1:$P
SHA=d8ced3bec8717ae034271478a994c1d16c2d398e
REV=bffb3df5a29440629464e5e839f4d214c8714c3d; U=https://huggingface.co/openbmb/VoxCPM2/resolve/$REV
export OMNIVOICE_DATA_DIR=$H/data OMNIVOICE_VOXCPM_MODEL=$W OMNIVOICE_TTS_BACKEND=voxcpm2 OMNIVOICE_PORT=$P
export OMNIVOICE_MCP_OUTPUT_MODE=files OMNIVOICE_MCP_BASE_PATH=$H/out
export OMNIVOICE_CPU_GENERATE_TIMEOUT_S=3000 OMNIVOICE_VOXCPM2_RECV_TIMEOUT_S=3000
app() {
  [ -f $H/app.ok ] && return
  git init -q $H/app; cd $H/app
  git fetch -q --depth 1 https://github.com/debpalash/voicestudio $SHA; git checkout -q FETCH_HEAD
  uv sync -q --locked --no-group cuda --no-dev --group cpu; touch $H/app.ok
}
weights() {
  [ -f $W/ok ] && return
  mkdir -p $W; cd $W; rm -f part.*
  for f in config.json special_tokens_map.json tokenization_voxcpm2.py tokenizer.json tokenizer_config.json audiovae.pth; do
    curl -fsSL --retry 5 -o $f $U/$f
  done
  # 64 MB pieces, 12 at a time; a piece that stalls is retried
  export U; S=4580080592; C=67108864
  seq 0 $(( (S-1)/C )) | xargs -P 12 -I{} bash -c 'a=$(( {}*67108864 )); b=$(( a+67108863 ))
    curl -fsSL --retry 8 --speed-limit 1000000 --speed-time 10 -r $a-$b -o part.$(printf %03d {}) $U/model.safetensors'
  cat part.* > model.safetensors; rm part.*
  sha256sum -c --quiet <<X
f7f964cfa9da23653baec6e6f7750719977ad944ed9f95fe52fe3a620506891d  model.safetensors
94b5d51e107e0507d4acc976cfdadb64edd6fd06d1f751dadbf2fd1594274bf1  audiovae.pth
X
  touch ok
}
up() {
  curl -sf $A/health >/dev/null && return
  mkdir -p $H/data $H/out
  weights > $H/weights.log 2>&1 & wp=$!
  app; cd $H/app
  setsid nohup .venv/bin/uvicorn main:app --app-dir backend --host 127.0.0.1 --port $P > $H/server.log 2>&1 & echo $! > $H/pid
  for i in $(seq 90); do curl -sf $A/health >/dev/null && break; sleep 1; done; curl -sf $A/health >/dev/null
  I=$A/engines/sidecar/voxcpm2/install
  if ! curl -sf $I/status | grep -q '"installed":true'; then
    curl -sf -X POST $I -H 'content-type: application/json' -d '{}' >/dev/null
    for i in $(seq 200); do curl -sf $I/status | grep -q '"installed":true' && break; sleep 3; done
    curl -sf $I/status | grep -q '"installed":true'
  fi
  wait $wp || { cat $H/weights.log; exit 1; }
}
case "$1" in
  up) up; echo "VoiceStudio ready: $A (API), $A/mcp/ (MCP)";;
  say) up
    python3 -c 'import json,sys; t,v=sys.argv[1:]; d={"model":"voxcpm2","input":t,"language":"fr","response_format":"wav","seed":7}
d["voice"]=v if v and " " not in v else "default"
if " " in v: d["description"]=v
print(json.dumps(d))' "$2" "$4" | curl -fsS $A/v1/audio/speech -H 'content-type: application/json' --data-binary @- -o "$3"
    echo "$3";;
  stop) kill $(cat $H/pid);;
  *) sed -n 2p "$0";;
esac
EOF
chmod +x /usr/local/bin/voicestudio
voicestudio up
# Whisper small: re-listens to every passage
D=/opt/voicestudio/models/whisper-small; mkdir -p $D
for f in config.json tokenizer.json vocabulary.txt model.bin; do
  [ -s $D/$f ] || { curl -fsSL --retry 5 -o $D/$f.tmp https://huggingface.co/Systran/faster-whisper-small/resolve/main/$f && mv $D/$f.tmp $D/$f; }
done
echo "  ok  voicestudio + whisper check"

# DeepFilterNet (MIT/Apache-2.0): removes the steady fan-like hiss from the voice
if ! deep-filter --version >/dev/null 2>&1; then
  T=$(mktemp); curl -fsSL --retry 3 -o "$T" https://github.com/Rikorose/DeepFilterNet/releases/download/v0.5.6/deep-filter-0.5.6-x86_64-unknown-linux-musl
  echo "70775e251eee44c0f2451a1e833326cf8bcbbe304d3e7cd12851e6fce72ef7da  $T" | sha256sum -c - >/dev/null && install -m755 "$T" /usr/local/bin/deep-filter; rm -f "$T"
fi
deep-filter --version >/dev/null && echo "  ok  deep-filter (voice cleaning)"
