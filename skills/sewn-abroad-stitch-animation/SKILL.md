---
name: sewn-abroad-stitch-animation
description: "Sewn Abroad's luxury atelier design: use for any Sewn Abroad page, tech pack or film that needs its colors, type, or the animated stitch line."
---

# Sewn Abroad — Atelier to technical construction

Use this for Sewn Abroad website art direction, tech-pack illustrations, motion and production imagery. Blake requested a coffee-stained, sepia-toned muslin and stitching ethos on December 30, 2026. Pair couture workroom tactility with the precision of high-performance outdoor garment engineering. The site should feel like an annotated tailor's working folio, not a generic clothing store, craft blog, orange-filtered vintage montage or factory catalog.

The local SITE-BRIEF.md proposes a technical jacket sketch assembled seam by seam as the visitor scrolls. Make actual stitch work the hero. Muslin is the prototype visual language; technical fabrics are the final material story. Never imply muslin is a waterproof performance fabric.

The links below work only inside the project repository. Read [Visual research and asset registry](references/visual-research.md) for imagery, footage, stitch diagrams and rights. Read [Animation treatment](references/animation-treatment.md) before implementing motion.

## Colors and type

Named by Blake on January 1, 2027. They replace the earlier proposed palette and typefaces.

- Parchment #EDE4D3, the main ground. Muslin #CABB9E, second ground. Sepia #967B5B, thread and bars, never small text on parchment. Coffee #59483B, dark bands and secondary text. Graphite #292724, text and darkest bands.
- Plus Jakarta Sans for everything, loaded with Vietnamese and Latin. Headlines light (250 to 300) with tight tracking and a line height of about 1.2.
- Full-width bands of these colors, thin rules instead of boxes, square corners, faint paper grain. No decorative numbering, illegible fake annotations, fake specifications or orange filter.
- Unbleached muslin, pencil, pattern paper and linen thread give way to woven technical nylon, ripstop, taped seams and hardware.

## The animated stitch line

Blake saw this live on the business plan page and said he really likes it (January 1, 2027). Reuse it as is.

- **Look:** a running stitch repeating every 18px, about 13px of rounded thread and a 5px gap, 2.4px thick, with a soft shadow so the thread sits on the cloth.
- **Motion:** the line sews itself from left to right over 2 seconds when it scrolls into view, once. The stitches stay fixed and a mask uncovers them. Never animate a dash offset, because that makes finished stitches slide.
- **Where:** under section headings, between two linked places (Denver to Hung Yen), and along payment or process arrows. Not around boxes or under body text.
- **By ground:** sepia thread on parchment, coffee thread on muslin, brightened thread on coffee and graphite.
- **Reduced motion:** the finished line shows at once.

```html
<style>
:root{--parchment:#EDE4D3;--muslin:#CABB9E;--sepia:#967B5B;--coffee:#59483B;--graphite:#292724;
/* one stitch: about 13px thread, 5px gap, soft shadow below */
--stitch:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='18' height='6'%3E%3Cpath d='M3 3.9H14' stroke='%23292724' stroke-opacity='.28' stroke-width='2.4' stroke-linecap='round'/%3E%3Cpath d='M3 2.6H14' stroke='%23967B5B' stroke-width='2.4' stroke-linecap='round'/%3E%3C/svg%3E")}
.seam{height:6px;background:var(--stitch) left center repeat-x}
/* darker thread on muslin */
.on-muslin .seam{--stitch:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='18' height='6'%3E%3Cpath d='M3 2.6H14' stroke='%2359483B' stroke-width='2.4' stroke-linecap='round'/%3E%3C/svg%3E")}
.on-coffee .seam{filter:brightness(1.9)}
/* sewing: a mask uncovers fixed stitches, they never slide */
.js .seam{clip-path:inset(0 100% 0 0);transition:clip-path 2s cubic-bezier(.5,.1,.2,1) .2s}
.js .seam.in{clip-path:inset(0)}
@media(prefers-reduced-motion:reduce){.js .seam{clip-path:none;transition:none}}
</style>
<div class="seam" aria-hidden="true"></div>
<script>
if('IntersectionObserver' in window){document.documentElement.classList.add('js');
const io=new IntersectionObserver(a=>a.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:0});
document.querySelectorAll('.seam').forEach(e=>io.observe(e))}
</script>
```

To put the line under a heading without extra markup, use the same rules on the heading block's `::after`.

## Companion details from the same page

- Partner cards are fabric swatches with pinked (zigzag) top and bottom edges and a faint weave.
- Process stages start at a pattern notch: a hairline with a short vertical tick.
- Cautions sit on light paper inside a thin dashed basting line.
- The sketch, pattern, engineering, stitch, garment film plays once when in view, with buttons for each scene, and is labelled as an AI illustration.

Working example: https://www.snowden-design.com/sewn-abroad-plan. Source: `data/business-plan/build/css.css` in the project repository.

## Workflow

1. Establish garment purpose and topology: an original unbranded technical fishing/outerwear shell, not a recognizable competitor design.
2. Assemble a reference board: historical stitch plates, couture toile, modern technical flat, seam cross-sections, real needle footage. Reference rights differ from publication rights.
3. Draw editable front/back flats with actual seams, panel edges and closures. Separate graphics from text; name every seam path. All unconfirmed dimensions/construction are concept-only.
4. Plan a meaningful transformation: drawing → basting/prototype → thread formation → panel assembly → technical material → finished garment.
5. Use deterministic scroll-linked vector paths with a stable-spaced stitch reveal; use real footage for tactility. Review physical accuracy and geometry.
6. Check mobile, reduced motion, rights and legibility. Follow the project's Wix embed and frontend-design workflow. Nothing published before Blake approves.

Do not imply stock, competitor or reference factory imagery is Sewn Abroad's own operation. Use public-domain/cleared assets and original drawings for deployment. Preserve unrelated project files and the brief's named process stages. Blake chose the colors and typeface and likes the stitch line; the rest is proposed. This is not a garment manufacturing specification.

## 2027-01-01 film refinement and language requirement
Blake requested a rendered video, not a live 3D model, for the five scenes: sketch, pattern, engineering, stitch, garment. Keep the film language-neutral, with selectable English/Vietnamese captions and Wix-localized overlays. The revised motion study features independent needle reciprocation and fabric feed from a generated macro image; it is a visual simulation, not verified real footage. For future production, prefer actual authorized sewing footage or validated animation. Do not include standalone lockstitch or stitch-classification diagrams; maintain accurate garment-level seam work. Read [the unified master prompt](../../prompts/SEWNABROAD-MASTER-APPAREL-TECH-PACK.md) and the [motion-film assets](../../assets/website-animation/atelier-film/README.md). For true CLO pattern or simulation work, use [clo3d-designer](../clo3d-designer/SKILL.md) and verify installed software first.
