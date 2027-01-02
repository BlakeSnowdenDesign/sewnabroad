# Handoff: Sewn Abroad

Written January 1, 2027, for the next session picking up this project. Blake's words: "push this entire project up to git HEB, and I'll have another session pick it up."

## The project

Sewn Abroad (working name, not final) takes American brands from a sketch to a finished first order at a Vietnamese factory, then hands them the factory relationship.

- **Blake Snowden:** web development and marketing. Founded Ape's Brain, technical fishing apparel.
- **Kryss Chung (she/her):** operations, finance, translation, client billing, receiving money and factory coordination. Based in Denver, fluent in Vietnamese.
- They split the company 50/50.

## Where things stand

| Work | State | Where |
|---|---|---|
| Vietnam factory research | Delivered, awaiting Blake's review. Desk research only | `data/factory-research/` |
| Business plan | Finished with the competitor pricing added, 20-page PDF. "The money test" section was removed at his request | `data/business-plan/` |
| Competitor tech pack pricing | Delivered, awaiting Blake's review | `data/competitor-research/` |
| Plan page for Kryss | Live with the new atelier design since January 1, 2027. Same file as `data/business-plan/sewn-abroad-plan.html` | https://www.snowden-design.com/sewn-abroad-plan |
| Email to Kryss | Drafted in Apple Mail. Not known whether Blake sent it | `conversations/07-draft-email-to-kryss.md` |
| Launch website | Draft brief. Its "on hold" color notes predate the atelier colors in the design skill | `SITE-BRIEF.md`, `skills/sewn-abroad-stitch-animation/SKILL.md` |
| Atelier film | Prototype videos made by a session on Blake's Mac | `assets/website-animation/atelier-film/` |
| Tech pack compendium | Added by the session on Blake's Mac | `data/tech-pack-compendium/CLAUDE-HANDOFF.md` |
| Interactive 3D tech pack | A tailored blazer prototype was pushed by another session. See below | `data/3d-tech-pack-blazer/README.md`, both briefs in `prompts/` |

## The 3D tech pack

Blake's goal: "build a digital, three-dimensional tech pack with all options as selectable."

He then paused it in this project: "Pause for now. I don't want you to be overwriting another thread." Nothing was built in this project. Another session has since pushed an interactive blazer prototype to `data/3d-tech-pack-blazer/`. A Claude Code session on his Mac, "Wix site development planning", has the same brief. **Ask Blake which session owns it before building.**

The sample garment in the brief is a sandstone technical shell with a hood, raglan sleeves, chest zip and welt pockets.

## What Blake has decided

- No markup on factory quotes. Clients pay for services, and the factory pays for the introduction or first order.
- He leans towards the client wiring the factory directly.
- On the plan page, the animated plan comes first, then the exact PDF below it. He rejected a restyled text version.
- Kryss's notes show on the page at once, with no password "yet", and each one emails him.
- Plus Jakarta Sans is the site typeface.
- This repository is public, at his choice.

## Claude's proposals, not confirmed by Blake

- All prices: tech pack $500 to $1,800, factory match $1,500, sampling $600 to $1,200, first order $1,500 to $4,000
- A single $3,200 package of tech pack, factory match and sampling
- A factory fee of 5% of the first order, between $500 and $2,500. A customs attorney should check it first
- A Colorado LLC, and starting part-time with three tests

## Open questions

- The final name, with trademark and domain checks
- Who makes the tech packs and takes the first sales calls
- Who actually sews for Wiser, whose site mentions more than 20 partner factories
- What Sourcing in Vietnam charges for its 30-day package. The first call is free
- US tariffs on Vietnam, which may change after hearings that start January 25, 2027

The plan's "For Blake and Kryss to decide" section has the full list.

## Changing the plan page

The page is one full-screen HTML embed on Blake's Wix site.

1. Edit the written plan: https://claude.ai/artifact/Rcv7tmCG7HhEuCSwLQpueG
2. Export the PDF and rebuild the page with the scripts in `data/business-plan/build/`.
3. Replace the embed, then check desktop and phone sizes.

**Take care with these:**

- The page loads its pictures and film from `assets/website-animation/atelier-film/` in this repository, at commit `8bb82be`. Making the repository private or rewriting its history can break the live page.
- A Wix publish pushes the whole site. Someone else may have unfinished edits, so compare drafts with the live pages first.
- Blake pre-approved publishing for specific updates only. Ask before publishing anything else.
- The embed `#html37` sends notes to the `PlanNotes` collection. The code is in `data/business-plan/build/wix-page-code.js`.
- The automation "Email Blake when a plan note is added" sends the alerts.
- Two hidden notes marked TEST are Claude's. They await Blake's OK to delete.

## Working in Git

- Use the branch `claude/project-thread-nthk3c`. It is the default and the only one on GitHub.
- Fetch before you push, and never force-push. More than one session uses this branch.
- **Blake's Mac copy** (`/Users/blakesnowden/WIX Claude/sewnabroad`) is on a local branch, `launch-site`, two days behind GitHub, with uncommitted files. Many have the same names as files here, so a plain pull will stop. Compare them first and do not overwrite them.

## Not in this repository

- Kryss's submitted notes, which are in Wix
- Kryss's personal email address, and one memory note about an unrelated page on Blake's Wix site
- Third-party skills in `.claude/skills/` on the Mac. `skills/README.md` gives sources and exact versions
- `HOUSE-RULES.md`, which `skills/README.md` mentions. It was not found in the Mac folder
- Most of the earlier naming chat, which needs Blake's sign-in

## Read next

1. `memory/MEMORY.md`, then the other files in `memory/`
2. `data/business-plan/Sewn Abroad business plan.md`
3. `conversations/01-project-chat.md`
