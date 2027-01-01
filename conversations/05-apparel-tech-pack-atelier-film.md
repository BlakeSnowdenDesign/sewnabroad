# SEWNABROAD thread handoff — apparel tech pack & atelier motion film
Date: 2027-01-01 (America/Denver). Thread condensed for Claude/Codex continuity; full master prompt is maintained separately.

## Blake's requests in sequence
1. “I want you to change this prompt to be a tech pack for apparel, but keep the same type of prompting for a 3D visualization” — adapt the Mongrain interactive building envelope assembly to apparel.
2. “ask to pull other skills already used in mongrain 3d buildings” — reuse skill set, source, camera/animation, interactions, exploded view and layer systems where practical.
3. “search the web and find me the most advanced tech pack apparel forms and designs we can use for reference” — curated genuine outerwear tech packs, real CAD examples, garment engineering, CLO and Browzwear.
4. “This is excellent. I want you to create one master prompt with literally everything I see above, with the exception of the lock stitching and stitch diagram with samples from Browzwear VStitcher CLO 3D / CLO- I would combine technical accuracy with the luxury atelier aesthetic we've been developing.” — master brief with source links, Mongrain reuse, luxury atelier art direction, and no standalone lockstitch/stitch diagrams.
5. “can you take a swing at 8. the website animation ? video. not 3d model.” — five-shot film: sketch, pattern, engineering, stitch, garment. Current deliverable MP4, not live 3D.
6. “I want to rerun your original prompt, the very detailed prompt above, with the information that this entire animation will need to be translated both English and into Vietnamese” — bilingual film, technical documentation and UI; visual master language-neutral.
7. “where is the existing atelier animation skill and visual treatment” — files in `skills/sewn-abroad-stitch-animation/`, with linked research and animation treatment.
8. “Can you pull the animation and create the animation ... I'd like to see the finished MP4” — rendered 12s silent 1080p 30fps film, selectable en/vi subtitles plus VTTs and poster; original generated artwork.
9. “can you make the sewing machine actually stitching the fabric ?” — created V2 using separated moving needle, thread, stationary presser foot and subtle fabric feed in a 2D compositor.
10. “are you on my github ?” — verified authenticated repository access with push permission. Local branch launch-site, remote default claude/project-thread-nthk3c. Existing atelier skill already on remote.
11. “push this thread and skills and promts” — handoff to existing remote branch, preserving unrelated changes.
12. “do you have CLO 3D designer” / “is there clo skills on github ?” — no installed CLO or connected tool in current local environment; researched existing GitHub pattern-making-skill and several CLO MCP bridges, documented in clo3d-designer.
13. “How is that software priced?” — official individual pricing $50/mo or $450/year, 14-day trial; eligible student $25/mo or $225/year; businesses with two or more employees incl CEO require business quote.

## Decisions
- Focus on original unbranded sandstone/sepia premium technical shell with consistent raglan sleeves, hood, chest zip and welt pockets.
- Creative aesthetic: coffee-stained parchment, delicate graphite, natural muslin, tactile technical fibers, restrained luxurious soft lighting.
- Primary benchmarks: CLO 3D/CLO-SET and Browzwear VStitcher; Mongrain systems for engineering motion and future interactions. No proprietary design replication.
- Use rendered video first. Future interactive 3D remains optional, not the requested deliverable.
- Keep visual MP4 language-neutral; English and Vietnamese VTT and optional selectable subtitle tracks. All future technical labels and site controls bilingual.
- Avoid standalone lockstitch diagrams, do not remove ordinary garment seam/stitch work.
- No website publication or verified actual CLO simulation performed. No license or third-party installation purchase authorized.

## Read in this order
- [Master prompt](../prompts/SEWNABROAD-MASTER-APPAREL-TECH-PACK.md) (full integrated bilingual development requirements and references)
- [Atelier animation skill](../skills/sewn-abroad-stitch-animation/SKILL.md), [motion treatment](../skills/sewn-abroad-stitch-animation/references/animation-treatment.md), [visual research](../skills/sewn-abroad-stitch-animation/references/visual-research.md)
- [Film folder README](../assets/website-animation/atelier-film/README.md) and [bilingual requirements](../assets/website-animation/atelier-film/BILINGUAL-PRODUCTION-REQUIREMENTS.md)
- [CLO 3D designer workflow](../skills/clo3d-designer/SKILL.md), [external repo candidates and pricing](../skills/clo3d-designer/references/github-integrations.md)

## Local deliverables
Existing working directory: `/Users/blakesnowden/WIX Claude/sewnabroad`. Under `assets/website-animation/atelier-film/`: clean V1/V2 film, bilingual V1/V2 film, 4-second standalone animated stitch, poster, original concept frames, Swift 2D stitch compositor, render scripts, VTT caption tracks and README. V2 rendered 1920x1080, 30 fps, 12 seconds, silent. The needle moves, thread follows motion and material advances subtly; simulated photography rather than filmed machinery or physically validated stitch formation. Sketch, pattern and exploded stages are still-based moving-image studies, not individually animated garment topology.

## Next steps for Claude
Review outputs and obtain art direction approval. Refine scene-level motion/real stitching footage, scene continuity and independent fabric panel movement as desired. Evaluate licensed CLO and audited agent bridges before installing anything. Retain a language-neutral master and request review of Vietnamese apparel terminology. Preserve permissions and independently verify any future commits/pushes.
