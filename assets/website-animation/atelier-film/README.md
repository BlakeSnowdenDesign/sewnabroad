# SEWNABROAD — Atelier motion-film proof of concept

A silent, 12-second, 1920 × 1080, 30 fps H.264 motion film. Original AI-generated visual concepts use a consistent original unbranded sandstone shell; these are illustrative, not evidence of real manufacturing or verified construction specifications.

Five scenes: sketch → pattern → engineering → stitch → garment. Slow 2D camera movements and cross-dissolves; no 3D model or simulated garment physics. This is an animation-edit prototype, not real sewing footage or physically complete garment assembly.

- `SEWNABROAD-Atelier-Film.mp4`: language-neutral video master for Wix.
- `SEWNABROAD-Atelier-Bilingual.mp4`: same video with selectable English and Vietnamese subtitle tracks.
- `SEWNABROAD-Atelier.en.vtt` and `SEWNABROAD-Atelier.vi.vtt`: web caption tracks to use according to the site's current language.
- `SEWNABROAD-Atelier-Poster.jpg`: final garment poster.
- `source/`: original generated assets and extracted shot frames.
- `render.sh`: reproducible FFmpeg render script for clean visual master.

Website integration: use the language-neutral master with native language-specific page copy and WebVTT tracks. Set English to en and Vietnamese to vi; never bake both languages into the graphic imagery. Autoplay muted inline only when visible, honor reduced motion, and provide manual playback/replay and accessible captions. Confirm Vietnamese industry terminology with a fluent apparel professional before production deployment. No site publication or Git push has been performed.

## V2 — moving needle and fabric

- `SEWNABROAD-Animated-Stitch.mp4`: four-second standalone macro, 1080p/30 fps.
- `SEWNABROAD-Atelier-Film-v2.mp4`: revised 12-second language-neutral film.
- `SEWNABROAD-Atelier-Bilingual-v2.mp4`: revised full film with optional English and Vietnamese subtitle tracks.
- `animate-stitch.swift` and `render-v2.sh`: reproducible 2D compositing and encoding source.

V2 animates the needle, visible thread and subtle fabric feed from the original generated photo. This is a visual simulation, not real machinery footage or a physically validated stitch-formation model. Original version remains preserved.

## GitHub handoff asset policy
The repository includes original-generation JPEG source copies for the five shots, scripts, bilingual tracks, and all text requirements. Full-resolution original PNG contact sheet and rendered MP4 masters remain in the local workspace; they can be regenerated from the compact source copies (minor JPEG differences) using `render.sh`, then `render-v2.sh`. The full-size masters are not silently assumed to be present in a fresh clone. The scripts prefer original PNGs if available.
