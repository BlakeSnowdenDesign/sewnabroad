# Motion design treatment — the living tech pack

Proposed web direction, not a final approved design or garment specification.

## Signature hero

A continuous scroll-driven transformation of a freshly drawn technical fishing shell. Open on a textured muslin sheet with a pencil flat. The visitor sees thread become a seam, panels assemble, and the sketch become a technical garment. The whole page feels like one atelier folio. Show the process, rather than explaining it with decorative copy.

| Scroll interval | Visible transformation | Motion |
|---|---|---|
| 0–16% | Flat drawing, construction lines, notches and grain arrows appear on warm pattern paper. | Overhead fixed composition, measured pencil reveal. |
| 16–34% | Shoulder/yoke, side, sleeve and hood panel outlines separate slightly. | Gentle orthographic parallax; pieces remain identifiable. |
| 34–52% | Basting appears along muslin seams; match cut to real needle entering cloth. | Macro, shallow depth of field, deliberate action. |
| 52–72% | Same geometry becomes finished construction: stable stitch marks build along panel paths; inset shows two-thread interlock or folded seam. | Sew along chosen paths with no sliding dashes. |
| 72–88% | Muslin visually transitions to ripstop or technical laminate. Zipper, reinforcement and selected tape emerge. | Surface reveal; actual tape insert only where appropriate. |
| 88–100% | Refined, original unbranded shell beside the clean technical flat. | Soft material light; settle to completed static state. |

Optional 6–10 s video loop: needle macro → line drawing match-cut → thread emerges → original shell reveal → dissolve to beginning. Keep the main scroll narrative non-looping.

## Technical micro-animations

- Basting: long removable stitches on cotton prototype, distinct from production seam.
- 301 lockstitch: upper needle thread through two plies and lower bobbin thread interlock between them; distinguish needle action from material feed. Use Coats and Threads references.
- Double topstitch: two parallel surface rows aligned with plausible seam geometry. Do not label all double rows flatlock.
- Bartack: short dense reinforcement at pocket opening/stress point, not decorative zigzags.
- Taped seam: distinct from sewing; adhesive tape centered over the inside seam. Never claim waterproof certification or performance without testing.

## Implementation contract

- Original layered SVG or Canvas technical flat; give seams meaningful IDs (front-raglan-left, hood-center-seam, chest-pocket-opening). Separate cut lines, finished edges, stitch paths and labels.
- Fixed stitch geometry revealed with traveling mask or discrete per-stitch opacity; avoid animating dashed stroke offset in a way that makes existing stitches slide. Normalize path length for solid tracing lines.
- Align sewn edges before revealing stitches. Preserve seam geometry across paper → muslin → technical fabric.
- GSAP/ScrollTrigger option: bind one normalized progress value, refresh geometry on resize, intentional reversal, no overlapping pinned regions. On Wix iframe, use an established parent scroll bridge or in-section interaction plus static fallback; iframe scroll is not parent scroll.
- Readable technical drawing at rest. Mobile: one dominant view plus short stitch reveal. Static completed garment for reduced motion/no autoplay, alt text, no critical information dependent on motion.
- Material stills AVIF/WebP, desktop 16:9 master, independent mobile poster, short compressed muted MP4/WebM for justified footage; small initial payload, lazy-load, pause offscreen.
- Separate typeset labels from imagery. Reject AI-generated pseudo-text, malformed needle motion, and inconsistent seam layout. Use real footage/controlled paths for mechanics.

## Original visual prompt starting points

**Illustration:** Archival high-end atelier technical plate on lightly coffee-washed unbleached muslin, original unbranded technical fly-fishing rain shell as proportional front/back orthographic flats, graphite linework, plausible raglan panels, dark tobacco stitch lines, fine notches/grain arrows, cotton weave, lightly mottled edges, restrained editorial art direction, generous negative space, no logos, no generated words.

**Macro:** Extreme macro industrial single-needle machine sewing two layers of matte technical ripstop nylon, visible presser foot/needle, real stitch formation and consistent feed, dark warm-grey thread, crisp ripstop grid, soft atelier light, subtle coffee-warm highlights and graphite shadows, natural colour, horizontal 16:9 frame, steady camera, no branding or faces. Inspect mechanics if generated.

**Muslin:** Overhead macro original jacket panel pattern on raw woven cotton muslin, dark hand-basting along marked curve, authentic pins/grain marks, aged paper at edge, linen neutrals, shallow natural shadows, atelier precision, no logos or text.

## Quality check and handoff

Make an approved moodboard and proof-of-concept stitch reveal before entire hero. Verify desktop/mobile, starting poster, scroll motion, completed still, reduced motion. Inspect seam alignment, realistic formation, material identity and rights. Provide editable paths, design tokens, original art, compressed exports and credits. No publication before Blake approves.
