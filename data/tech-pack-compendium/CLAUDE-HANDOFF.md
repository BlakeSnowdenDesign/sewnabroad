# SEWNABROAD — Claude pickup: parametric 3D apparel tech packs

**2027-01-01 | Research/specification handoff, not a completed 3D garment**

Read this directory in conjunction with the existing repository `HANDOFF.md` and `SITE-BRIEF.md`. This is an additive handoff; do not overwrite the other Claude session's website or video work.

## Read first
1. `TECH-PACK-COMPENDIUM.md` — research, garment taxonomy, measurement and construction descriptions, source index.
2. `../../prompts/SEWNABROAD-PARAMETRIC-3D-TECH-PACK.md` — new master workflow for garment-specific 3D tech packs.
3. `compendium.json` — consolidated machine-readable data; the TSV files and `universal-fields.json` are the structured source of truth.
4. `EXAMPLE-HARDSHELL-3D-PROMPT.md` — generated technical shell example, **concept only**.
5. Existing creative context: `../../prompts/SEWNABROAD-MASTER-APPAREL-TECH-PACK.md`, `../../skills/clo3d-designer/SKILL.md`, `../../skills/sewn-abroad-stitch-animation/references/animation-treatment.md`, and `../../assets/website-animation/atelier-film/`.

## Run from the repository root

```bash
python3 data/tech-pack-compendium/generate_prompt.py --validate
python3 data/tech-pack-compendium/generate_prompt.py --list
python3 data/tech-pack-compendium/generate_prompt.py hardshell --add vents,cuff_opening --input data/tech-pack-compendium/example-input-hardshell.json --output hardshell-prompt.md
```

Scope: 60 research references, 59 garment profiles, 169 measurement definitions, 57 construction modules and 284 technical field entries in 14 universal sections. All 59 baseline profiles rendered successfully during local validation. Candidate options and POMs need garment-specific confirmation; sample measurements are explicitly reference-only and never auto-filled. No production CAD garment, cloth simulation or validated pattern exists in this handoff. CLO/Browzwear capabilities are references, not assertions of installed software.

## Creative and technical requirements

- Preserve SEWNABROAD's luxury atelier direction: warm ivory/muslin, graphite technical drawings, restrained sepia, accurate construction, and photoreal fabric. The final palette remains pending Blake's approval; Plus Jakarta Sans is approved.
- English and Vietnamese labels, overlays and callouts must share stable data IDs. Factory team should review translations.
- Distinguish actual pattern/CAD geometry and validated measurements from a visual concept. Do not invent missing numerical dimensions or simulation results.
- Keep real garment seam construction, but exclude standalone lockstitch diagrams or sample charts as requested.
- For website animation, preserve the separate MP4/video track and consider real interactive model output only where requested. Obtain approval before publishing a Wix page or overwriting work.
