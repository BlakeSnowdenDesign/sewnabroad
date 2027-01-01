#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .render
# 12-second silent 1920x1080 website motion study, 30 fps.
# Pre-upscale prior to zoompan for smooth subpixel camera motion.
shot() {
  local input="$1" target="$2" z="$3" x="$4" y="$5"
  [[ -f "$input" ]] || input="${input%.png}.jpg"
  ffmpeg -hide_banner -loglevel error -y -i "$input" \
    -vf "scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,zoompan=z='$z':x='$x':y='$y':d=84:s=1920x1080:fps=30,setsar=1,format=yuv420p" \
    -frames:v 84 -an -c:v libx264 -preset fast -crf 17 ".render/$target.mp4"
}
# Every shot uses a different slow camera angle, motion and focus.
shot source/sketch.png sketch '1.005+0.065*(1-cos(PI*on/83))/2' 'iw/2-iw/zoom/2' 'ih/2-ih/zoom/2'
shot source/pattern.png pattern '1.10-0.085*(1-cos(PI*on/83))/2' '(iw-iw/zoom)*0.58' '(ih-ih/zoom)*0.5'
shot source/engineering.png engineering '1.015+0.055*(1-cos(PI*on/83))/2' '(iw-iw/zoom)*0.47' '(ih-ih/zoom)*0.52'
shot source/stitch.png stitch '1.10+0.07*(1-cos(PI*on/83))/2' '(iw-iw/zoom)*(0.62-0.14*(1-cos(PI*on/83))/2)' '(ih-ih/zoom)*0.60'
shot source/atelier-finished-garment.png finished '1.05-0.05*(1-cos(PI*on/83))/2' '(iw-iw/zoom)*0.68' '(ih-ih/zoom)*0.52'
ffmpeg -hide_banner -loglevel error -y \
  -i .render/sketch.mp4 -i .render/pattern.mp4 -i .render/engineering.mp4 -i .render/stitch.mp4 -i .render/finished.mp4 \
  -filter_complex_threads 2 \
  -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=2.3[x1];[x1][2:v]xfade=transition=fade:duration=0.5:offset=4.6[x2];[x2][3:v]xfade=transition=fade:duration=0.5:offset=6.9[x3];[x3][4:v]xfade=transition=fade:duration=0.5:offset=9.2,format=yuv420p[v]" \
  -map "[v]" -an -c:v libx264 -preset medium -crf 19 -movflags +faststart -t 12 SEWNABROAD-Atelier-Film.mp4
ffmpeg -hide_banner -loglevel error -y -ss 11.75 -i SEWNABROAD-Atelier-Film.mp4 -frames:v 1 -q:v 2 SEWNABROAD-Atelier-Poster.jpg
