# SEWNABROAD — Master apparel engineering and digital tech-pack development prompt
**Version:** 2027-01-01 | **Audience:** Claude Code, Codex, creative developers, apparel CAD specialists
**Languages:** English (en) and Vietnamese (vi)

## Project overview
Develop a premium interactive apparel engineering and garment construction experience for the SEWNABROAD Wix Studio website. Show how an original technical garment progresses from a designer's graphite concept and two-dimensional cutting patterns through fabric selection, component engineering, garment assembly, technical documentation, quality control, and finished production. Communicate the company's sketch-to-first-order service without claiming any unverified garment, supplier, factory or test results.

The long-term optional interactive experience should combine the functional precision of CLO 3D / CLO-SET and Browzwear VStitcher, industrial CAD, Mongrain exploded-system engineering, editorial fashion presentation, traditional luxury atelier craft, and cinematic product demonstration. The **current deliverable is a rendered website video, not a live 3D model**. The 3D requirements below are future-capability references and source-production workflows; do not replace the requested MP4 with WebGL.

## Existing skills and repository reuse
Before developing, read the SEWNABROAD design record, `skills/sewn-abroad-stitch-animation/SKILL.md` and its linked visual-research and animation-treatment references. Find existing Mongrain 3D building envelope visualization source, master skill-set assets and repos. Reuse tested functionality after inspecting it; no assumed access or invented implementation.

Review Three.js, WebGL, interactive exploded views, sequential component assembly/disassembly, GSAP timelines/scroll-trigger, camera interpolation/orbits/focus, raycasting and hover/click selection, anchored callouts, isolation/transparency/cutaways, PBR materials, GLB/GLTF optimization, mobile interaction, adaptive rendering and Wix integration. Map building cladding to shell; waterproof membrane to technical textile barrier; insulation to garment insulation; interior assembly to lining; fastening to stitching/hardware; flashing to seam tape; building components to garment panels; cutaways to textile sections; BIM records to technical packs. Preserve original SEWNABROAD visual identity, not the appearance of Mongrain or commercial CAD software.

Relevant existing skills to evaluate and use where available: architectural-3d-visualization, architectural-material-studies, 3d-interaction-contract, media-3d, spline-3d, gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-performance, gsap-react, cinematic-web-techniques, motion-primitives, ui-motion-libraries, background-motion, style-sampling, awwwards-web-design, responsive-layout, accessibility-seo, media-use, wix-embed-page-build, wix-delivery, wix-media-pipeline, webapp-testing, web-design-guidelines, master-headless-design-skill-pack, hyperframes-video. Do not claim that a Mongrain repository or named skill was inspected unless access was verified.

## Primary industry reference platforms

### CLO 3D / CLO-SET
Study realistic geometry and draping, digital pattern pieces, relationships between 2D patterns and 3D garment, virtual prototyping, material placement and fabric behavior, manufacturing annotation, measurement points, BOM/POM, colorways, internal construction, schematic renders, web and Excel tech packs, and exploded garment animation.
- https://www.clo3d.com/
- https://support.clo-set.com/hc/en-us/articles/45303161788057-3D-Tech-pack
- https://support.clo-set.com/hc/en-us/articles/45303219780377-Web-Tech-Pack-Construction
- https://support.clo3d.com/hc/en-us/articles/115000411227-Schematic-Render
- https://www.behance.net/gallery/182088681/3D-Digital-Fashion-Tech-Jacket-Concept
- CLO official exploding garment tutorial: https://www.youtube.com/watch?v=CrCs-yNL5EY — morph targets and keyframes
- CLO official jacket construction tutorial: https://www.youtube.com/watch?v=5fKRr3CKpsI
- CLO sewing and simulation basics: https://www.youtube.com/watch?v=ycA5PIgP9qA

### Browzwear VStitcher
Study production-grade virtual garments, digital twins, pattern and fit accuracy, technical fabric behavior, digital sampling, material libraries, BOM, manufacturing documentation, trim integration and editable documentation.
- https://browzwear.com/
- https://browzwear.com/use-cases/design
- https://browzwear.com/blog/vstitcher-and-lotta-update-techack-now-available-in-excel-format
- https://help.browzwear.com/en/articles/13065818-creating-a-tech-pack

Source publicly available screenshots and samples from both platforms for reference only. Build a distinct original experience; do not copy proprietary interfaces or competitor products. Actual CLO execution requires licensed installed software and a verified compatible integration; see `skills/clo3d-designer/SKILL.md`.

### Additional benchmarks
- Lectra Modaris (industrial pattern development, seam allowances, grading, notches, virtual prototypes): https://www.lectra.com/en/fashion/products/modaris
- Techpacker (professional garment specifications and documentation): https://techpacker.com/blog/tech-packs/what-is-a-tech-pack/ and https://techpacker.com/blog/tech-packs/how-to-make-a-clothing-tech-pack/

## Advanced reference library
Prioritize these documents by relevance to technical outerwear; rankings are project judgments, not industry rankings.
1. Advanced waxed-cotton hunting jacket, 16-page sample: https://www.fush.rs/documents/Sample_Tech_Pack_Advanced.pdf
2. Technical ski jacket, 11-page package: https://static1.squarespace.com/static/6417b975e77cf06d37e3f442/t/646fda3411dfb258c3154a85/1685051957186/Ski%2BJacket%2BTechPack.pdf
3. Kathryn McCarthy outerwear CAD and tailoring: https://kathrynmccarthy.com/project/outerwear-tps/
4. British Fashion Council pattern-cutting portfolio: https://www.britishfashioncouncil.co.uk/uploads/files/1/graduatepreview/90/GRACIE-CLARKE-portfolio.pdf
5. Leather biker jacket: https://www.behance.net/gallery/247024017/Leather-Biker-Jacket-Tech-Pack-for-Production
6. Techpacker full guide: https://pages.techpacker.com/hubfs/Ebook%20for%20The%20Ultimate%20guide%20to%20Tech%20packs%20.pdf
7. Puffer/down tech pack: https://www.behance.net/gallery/245321015/Puffer-Down-Jacket-Tech-Pack-Template
8. Trench coat blueprint: https://www.behance.net/gallery/243725879/Tech-Pack-Trench-Coat-Fashion-Design-Apparel-Blueprint
9. University of Fashion, 23-page leather jacket package: https://www.universityoffashion.com/lessons/tech-pack-leather-jacket/
10. Mont Gear outerwear documentation: https://montgear.com/tech-pack-development/
Additional: https://www.behance.net/gallery/100304925/Apparel-Tech-Pack-Portfolio ; https://www.behance.net/gallery/193783177/Tech-Pack-Process ; https://www.garmentspec.com/tech-pack-examples/ ; https://www.appareldatabase.com/ ; https://www.coroflot.com/ZAGdesigner/Technical-Flats-Sketches.

Study front/back/side technical flats, annotations, POM, construction details, internal/external panels, patterns, fabric and trim swatches, grading/tolerances, BOM, material quantities and quality-control workflows. Catalogue each reference by purpose and asset rights. Samples are not certified production specifications and may not be reused verbatim without authorization.

## Luxury atelier design ethos
Combine technical accuracy with the SEWNABROAD luxury atelier aesthetic: coffee-stained but restrained parchment, sepia drawings, unbleached muslin, fine graphite, tactile fibers, delicate annotations, authentic pattern markings, photographic textile surfaces, natural folds and shadows, soft directional window light, refined editorial typography, negative space, subtle grid and precise motion.
Proposed colors: parchment #EDE4D3, muslin #CABB9E, sepia #967B5B, coffee #59483B, graphite #292724. Refer to the project brand record and atelier skill for alternate tones; these colors are a proposed study, not final approval. Avoid neon CAD, sterile dashboards, cartoon cloth, fake details, unreadable generated lettering, game-like effects and excessive orange tint. Preserve the house rule against decorative on-screen numbering.

## Master garment
Original, unbranded premium technical field/expedition shell jacket as initial demonstration. Potential alternative styles: waterproof shell, utility jacket, insulated outerwear, luxury tailored coat. Use consistent body panels, raglan/articulated sleeves, hood/stand collar, asymmetric chest zip, welt pockets, cuff/hardware, plausible lining and seam finishing. Do not imitate a particular branded product. Preserve topology, color and proportions across all scenes; only depict membrane, reinforcement, seam tape and performance claims that are applicable and verified.

## Current priority: website motion-film (MP4, not interactive 3D)
Create a cinematic 12-second or comparably concise silent 1920x1080 30 fps film, with no baked-in text. It may use authored 2D animation, authorized real footage, or prerendered garment geometry when available. The final form is video, not a WebGL model. Keep the photographic language consistent, with restrained camera movements, natural detail, cloth-like motion, and match cuts. Use realistic actual fabric sewing footage when authorized; if simulated, explicitly label it a visual simulation and validate the appearance. Do not make standalone lockstitch or stitch-classification diagrams.

Five scenes:
- **The Sketch / Bản phác thảo:** Graphite technical flats emerge on parchment. Front/back elevations, clean drafting marks and an original jacket drawing.
- **The Pattern / Bộ rập:** Muslin cutting pieces reveal grainlines, notches, seam allowance and component relationships. Flat panels, sleeves, hood, facings and pockets.
- **The Engineering / Kỹ thuật cấu tạo:** Fabric components lift from the work surface into an exploded silhouette. Original matching cloth geometry, soft shadows, authentic texture; move panels independently and with material flexibility where possible. Not rigid metal.
- **The Stitch / Đường may:** Macro sewing shot. Needle visibly reciprocates into the fabric, upper thread follows the needle/tension, fabric advances during the clearance phase, and seam grows progressively. Show the actual craft, avoiding abstract stitch charts, fake thread behavior, or manufacturing claims. Prefer real footage or robust controlled motion.
- **The Garment / Sản phẩm hoàn thiện:** Complete photorealistic garment reveal: subtle textile sheen, realistic drape, fine seam lines, hardware and soft atelier lighting. Preserve negative space for optional site text.

Use the existing motion-film source at `assets/website-animation/atelier-film/` as a starting point. V2 contains a 2D needle animation, not a physical stitch simulator. The pattern and exploded shots are cinematic still-based treatments; independent cloth morph/assembly is a future refinement. Keep previous versions.

## Optional future interactive module
If explicitly commissioned after the MP4: create an initial exploded view and smooth construction sequence followed by continuous 360° orbit/zoom/pan, component hover and click-to-lock, camera focus/reset, isolation, assembled/exploded toggle, 2D pattern view, 3D view, internal layers/cutaways, localized descriptions linked to geometry, material views, measured overlays, links to relevant service pages, play/pause/replay, reduced-motion fallback. No generic enterprise UI. Use accessible keyboard alternatives and touch controls. Create original, optimized assets and ensure Wix embed/headless integration. Don't build this instead of the video.

## Master technical pack — 20 sections
1. Product overview: style ID, category, season, version, sample size/range, description.
2. Design: sketches, creative intent, requirements, original references.
3. Technical flats: front/back/side/internal views, details.
4. 3D garment: authorized realistic model and render views.
5. Exploded construction: separate component relationships.
6. Cutting patterns: outlines, identifiers, seam allowances, grainlines, notches, cut quantities, assigned materials.
7. Fabric specifications: composition, GSM, construction, finish, color, stretch, source.
8. Textile layers: face, membrane, backer, lining, insulation, reinforcement, bonding.
9. BOM: components, identifiers, descriptions, quantities, trims, hardware, color, supplier.
10. Seam engineering: garment seam positions, allowances, reinforcement, finishing, sealing where applicable.
11. Manufacturing sequence: patterns, cutting, preparation, assembly, component attachment, finishing, inspection.
12. Internal construction: lining, facing, interfacing, reinforcing, hidden pockets/structure.
13. Hardware/trim: zippers, buttons, snaps, cords, toggles, buckles, care labels.
14. POM: lengths, chest, shoulder, sleeve, waist, hem, cuffs, other garment-specific data.
15. Grading/tolerances: base size, range, tolerances, fit.
16. Materials/colorways: alternatives, approved colors and matching.
17. Branding: logo/embroidery/print placement, woven/care/size labels.
18. Performance testing: applicable water/breathability/abrasion/tear/seam/color/dimensional requirements.
19. Quality control: inspect, measure, samples, revisions and production approval.
20. Finishing/packaging: press, presentation, labeling, folding, packaging, shipping.

Connect data to stable geometry IDs. Use real authorized specifications and label illustrative example data. Never invent test results, supplier relationships, production capabilities, dimensions or certifications.

## Fabric cross-sections and material engineering
Adapt Mongrain cutaway methodology to textile construction: shell, waterproof/breathable membrane, backer, lining, reinforcement, insulation and seam tape where appropriate. Use physical depth, textures, material differentiation, PBR base-color/normal/roughness/height maps, realistic folds, drape and soft shadows. Use authorized CLO/Browzwear exports where available. Distinguish muslin prototype from performance fabric.
References: https://www.bemisworldwide.com/wp-content/uploads/2021/03/Bemis_SeamTape3L_SelectorGuide.pdf ; https://www.goretexprofessional.com/sites/default/files/images/gore-tex-chemical-splash-garments/gore-chem-splash-literature-060322-fnl-lr-2.pdf ; https://www.adhesivefilms.com/index_htm_files/EnglishCOMPLETE_Compressed.pdf. No standalone lockstitch diagram examples in the deliverable.

## Motion and interface
Fine graphite reveals, controlled camera choreography, macro-to-wide transitions, slow easing, staggered panels, stable stitch positions, realistic cloth tension, subtle material texture and light. Avoid aggressive spinning, random effects, floating fake annotations and synthetic-looking stiffness. Controls if needed: Play, Pause, Replay, Reset, Exploded/Assembled, 2D/3D, internal construction, materials, technical specifications, measurements, annotations, component selection, rotate/zoom. Website film is silent, inline, optional replay, no mandatory interaction. Labels use words rather than decorative numbers.

## Mandatory bilingual localization (English and Vietnamese)
Both languages are first-class in the ENTIRE experience: every website scene title, captions, controls, alt text, technical labels, error messages, measurement descriptions, service links, BOM/POM, material specifications, testing, QC and metadata. Keep one language-neutral visual film; provide matched EN/VI WebVTT caption tracks, optional localized overlays, transcripts, and an optional MP4 with selectable subtitle tracks. Do not embed both languages into the image. Use stable IDs and consistent timings. Preserve playback position and selected state on language switch. Respect Wix language selection and provide independent localized copy and SEO where appropriate. Use UTF-8, full Vietnamese glyph support, test line wraps and responsive layouts, and preserve actual numeric values, IDs and units across both languages. Use industry terminology (rập, đường may, vải, phụ liệu, bảng thông số, định mức), with technical specialist review; preserve abbreviations e.g. BOM, POM, GSM, CAD as needed. No unreviewed machine translations presented as final. See `assets/website-animation/atelier-film/BILINGUAL-PRODUCTION-REQUIREMENTS.md`.

## Implementation requirements
For film, use reproducible editable source, author scene geometry and assets with intentional layers, FFmpeg or existing HyperFrames skill, 1080p H.264 MP4 + poster and language-neutral master. For any eventual interactive module use suitable Three.js/WebGL, React Three Fiber/Drei if compatible, GSAP, GLTF/GLB, morph targets/precomputed garment deformation, compressed geometry and textures (Draco/Meshopt, KTX2 where useful), responsive adaptive resolution, lazy loading, pause offscreen, reduced motion/static fallback, keyboard/touch access. Profile actual performance before deployment. Do not use 3D just because the reference uses it.

## Development and handoff
1. Read brand record and existing Mongrain/SEWNABROAD skills, inspect repositories, reference examples and verified data.
2. Storyboard and obtain visual approval; original garment and consistent palette.
3. Develop authorized pattern/garment assets, textures, illustrations, macro imagery and controlled motion.
4. Build film first, then optional 3D module only if requested.
5. Localize technical documentation and site experience.
6. Render and inspect every scene, actual motion, transitions, technical accuracy, EN/VI caption timings, mobile and reduced motion; document limitations and AI/stock provenance.
7. Package source, model/asset manifest, scripts, tests, editable technical data, references, README, language files and handoff; keep existing work intact. Push verified changes to the appropriate GitHub branch with permission. No publication without Blake's approval. Do not claim Git push or software integration unless verified.

**Final creative standard:** the accuracy of CLO 3D, manufacturing intelligence of Browzwear, interactive engineering sophistication of Mongrain, warmth and tactile material authenticity of the SEWNABROAD luxury atelier. From concept to construction; from pattern to production.
