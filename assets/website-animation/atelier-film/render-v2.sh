#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .render
# Build the original scene clips if they are not already available.
[[ -f .render/sketch.mp4 && -f .render/finished.mp4 ]] || ./render.sh
swiftc -O -module-cache-path /tmp/swift-sewn-cache animate-stitch.swift -o .render/animate-stitch
stitch_source=source/stitch.png
[[ -f "$stitch_source" ]] || stitch_source=source/stitch.jpg
.render/animate-stitch "$stitch_source" | ffmpeg -hide_banner -loglevel error -y -f rawvideo -pixel_format bgra -video_size 836x470 -framerate 30 -i - -vf "scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p" -an -c:v libx264 -preset medium -crf 18 -movflags +faststart SEWNABROAD-Animated-Stitch.mp4
ffmpeg -hide_banner -loglevel error -y -i SEWNABROAD-Animated-Stitch.mp4 -t 2.8 -c:v copy -an .render/stitch-animated.mp4
ffmpeg -hide_banner -loglevel error -y -i .render/sketch.mp4 -i .render/pattern.mp4 -i .render/engineering.mp4 -i .render/stitch-animated.mp4 -i .render/finished.mp4 -filter_complex_threads 2 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=2.3[x1];[x1][2:v]xfade=transition=fade:duration=0.5:offset=4.6[x2];[x2][3:v]xfade=transition=fade:duration=0.5:offset=6.9[x3];[x3][4:v]xfade=transition=fade:duration=0.5:offset=9.2,format=yuv420p[v]" -map "[v]" -c:v libx264 -preset medium -crf 19 -an -movflags +faststart -t 12 SEWNABROAD-Atelier-Film-v2.mp4
ffmpeg -hide_banner -loglevel error -y -i SEWNABROAD-Atelier-Film-v2.mp4 -i SEWNABROAD-Atelier.en.vtt -i SEWNABROAD-Atelier.vi.vtt -map 0:v:0 -map 1:0 -map 2:0 -c:v copy -c:s mov_text -metadata:s:s:0 language=eng -metadata:s:s:0 handler_name=English -metadata:s:s:1 language=vie -metadata:s:s:1 handler_name=Vietnamese -disposition:s:0 0 -disposition:s:1 0 -movflags +faststart SEWNABROAD-Atelier-Bilingual-v2.mp4
