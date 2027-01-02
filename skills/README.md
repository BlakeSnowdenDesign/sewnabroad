# Skills

Copied here because they are Blake's own uploaded skills and relate to this work:

- `wix-editor-open`: open and drive the Wix editor
- `wix-embed-page-build`: Snowden Design house style for Wix embed pages
- `frontend-design`: general design guidance (Apache 2.0 license included)

Created for this project:

- `sewn-abroad-stitch-animation`: atelier colors and type, the animated stitch line from the live plan page with ready-to-use code, stitch construction references and asset registry

Not copied, because they are built into Claude or come with plugins:

- **Built in:** android-widget-builder, iphone-widget-builder, artifact-emulator, docs, google-workspace, computer-use, chrome-browser, built-in-browser, deep-research, import-memory, morning, skill-creator, theme-factory, mcp-builder, canvas-design, xlsx, pptx, pdf, docx
- **Plugins:** SearchFit SEO, Design, Adobe for Creativity, Figma, Productivity, Marketing, Cowork plugin management

## Apparel CAD and bilingual website motion
- [clo3d-designer](clo3d-designer/SKILL.md): original garment drafting, CLO/Browzwear workflows, vetted-by-reading integration candidates (not installed), technical pack exports.
- [SEWNABROAD master development prompt](../prompts/SEWNABROAD-MASTER-APPAREL-TECH-PACK.md): unified English/Vietnamese brief and references.
- [Atelier film handoff](../assets/website-animation/atelier-film/README.md): rendered video prototype, animation source and bilingual requirements.

## Third-party skills installed for this project
Installed 2027-01-01 with Blake's approval, in `.claude/skills/` (this project only). All MIT; each folder keeps its license. Copied unmodified from these exact versions:

| Skills | Source | Commit |
|---|---|---|
| `threejs-materials`, `-textures`, `-lighting`, `-shaders`, `-loaders`, `-asset-pipeline`, `-interaction`, `-performance` | [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | `9dd1234d3a3bbc23be6d0d46bce63c2962b940c6` |
| `pattern-making` | [adriendelmas/pattern-making-skill](https://github.com/adriendelmas/pattern-making-skill) | `3d40085b8aabec6c981aae05cca5f68edc2a7ab2` |
| `vietnamese-landing-copy` | [trussary/vietnamese-language-skill](https://github.com/trussary/vietnamese-language-skill) | `7002e83ae29f3bece98e3e68f410969852d4b2e9` |

- The Three.js skills target r188; the Mongrain Woodtek explorer uses 0.160. Check APIs before reusing its code.
- Most `pattern-making` outerwear knowledge is marked unverified by its author. Have a pattern maker check drafts.
- Kryss approves all Vietnamese wording. HOUSE-RULES.md overrides these skills.
- CLO bridges are not installed.
