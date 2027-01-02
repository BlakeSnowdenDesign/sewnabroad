# SEWNABROAD — Tailored blazer | 3D tech pack prototype

**SA-BLZ-CONCEPT-001 · V0.1 · CONCEPT ONLY · English and Vietnamese**

Selected by Blake: tailored blazer; interactive website-ready 3D prototype with provisional technical specifications. This is an original, single-breasted notch-lapel, two-button, fully lined blazer concept in espresso; the palette, fit, trim and construction remain unapproved.

## Open and explore

Open **SEWNABROAD-Blazer-Tech-Pack.html** in a WebGL2-capable browser. It includes the model data, the GLB download and an offline poster fallback; no remote JavaScript, CDN or separate media is needed. Drag to orbit, scroll to zoom, select a mesh or component group, toggle assembled/exploded/interior/seams, play assembly, inspect measurement anchors and schedules, switch EN/VI, and explore three appearance colorways plus visible button/flap options. Pattern map is a conceptual schematic, not CAD or a measured pattern. A size selection switches the proposed table values only, not the geometry. The appearance options hide existing meshes and do not create new patterns or revise the base BOM/POM.

The viewer uses original native WebGL2, not proprietary CLO/Browzwear code. Use a separate hosted page or iframe for Wix after reviewing the model and testing it in your actual Wix environment. Do not overwrite or publish the parallel website/film work.

## Files

- `SEWNABROAD-Blazer-Tech-Pack.html`: self-contained interactive viewer, embedded base GLB and fallback image.
- `SEWNABROAD-Blazer.glb`: standard glTF 2 binary with 60 named concept mesh nodes; Y up, Z toward garment front, meters. Separate panel/layer/trim identity and exploded translation in node extras. Generic GLB viewers can inspect the assembled geometry; the custom HTML supplies the specific interaction logic.
- `blazer-tech-pack.json`: component manifest, materials, measurement definitions, BOM and conceptual assembly sequence.
- `blazer-pom.csv`: provisional S/M/L chart, 37 measurement rows, English/Vietnamese methods and tolerances. No approved numerical values.
- `blazer-bom.csv`: nine provisional materials and trim entries.
- `blazer-assembled-preview.jpg` and `blazer-exploded-preview.jpg`: offline rendered images from the real scene geometry (not photos).
- `build_model.py`, `viewer-template.html`, `blazer-scene.json`, `render_preview.py`, `validate_model.py`: editable sources and structural validation. Python build uses numpy and Pillow.
- `VALIDATION.json`: local structural QA result. The WebGL renderer could not be opened in the restricted browser environment; the script was syntax-checked and mock-DOM state logic tested with Node, GLB/scene consistency validated, and the original mesh rendered offline. Live interaction and Wix-specific browser testing remain required.

## Technical limits and release gate

This is a manually sculpted procedural visualization, **not a simulated or graded digital sample**. No approved body chart, pattern curves, physical fabric measurements, size grade, supplier details, real seam edge pairings or sample fit information were supplied. The 3D components visualize engineering relationships, but are not closed manufacturing solids or cutting patterns. The buttonholes and twin vents are markers rather than cut-open geometry. The model is not a photoreal cloth simulation. POM overlays mark approximate positions; proposed values are not extracted from the mesh. Colorways and trim options are appearance studies, not revised production configurations. The Vietnamese terminology requires review by a qualified technical team.

To reach production status, obtain the original style measurements, target body chart, approved fabrics, patternmaker's panels, seam allowance/notches/edge mates, actual closure and trim specifications, then draft and simulate in licensed apparel CAD, fit and grade against a physical sample. Preserve component IDs for web annotations. No standalone lockstitch chart or sample diagram has been included.

## Rebuild from source

From this directory:
```sh
python3 build_model.py
python3 render_preview.py
python3 build_model.py
python3 validate_model.py
node test-viewer-state.cjs
```

The second build embeds the rendered fallback, geometry and GLB in the offline viewer. The HTML is large because it is self-contained. For production Wix hosting, externalize the scene/GLB and compress and lazy-load as appropriate; test WebGL, touch, labels, reduced motion and responsive layout before integrating.
