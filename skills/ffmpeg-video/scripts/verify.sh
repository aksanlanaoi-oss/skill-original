#!/bin/sh
# Verify a video file: duration, size, codecs, resolution, fps, audio format.
# Usage: verify.sh <file>
set -eu
if [ $# -ne 1 ]; then
  echo "usage: verify.sh <file>" >&2
  exit 2
fi
exec /usr/bin/ffprobe -v error \
  -show_entries format=duration,size \
  -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels \
  -of default=noprint_wrappers=1 "$1"
