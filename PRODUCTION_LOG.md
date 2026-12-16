# Production log: "يحصل اي لو | what if"

Coordination file for every agent (or person) working on the channel in parallel. Read it before starting anything. **Every new idea, episode, short or clip gets a row here the moment it exists, and its status is updated as it moves.** One idea, one row. Do not delete rows; change the status.

Channel: YouTube @demmywhatif, TikTok demmywhatif. Mascot: Demmy. Repo: bx0-0/Animation-studio (private). Style rules: `docs/STYLE_GUIDE.md`.

Hard rules (from the owner, Saber):
- Quality and look never change. Do not touch engine pixels.
- Nothing is published without his explicit ok. Agents never publish.
- SFX only, no background music. Narration is recorded by Main (voice Sadachbia). Scripts are natural Egyptian colloquial.

## 1. Ideas and episodes

Status values: `idea` (proposed, not chosen) / `chosen` (owner picked it) / `script` / `strips` (scene review) / `draft` / `final` (rendered, approved) / `archived` (on Mega) / `published` (owner confirmed it is live).

| # | Title | Format | Status | Notes |
|---|-------|--------|--------|-------|
| Ep1 | يحصل اي لو الجاذبية اختفت (gravity) | Short only (9:16, 1:50) | published, archived | No long version exists. First short went live on TikTok 2026-11-25. Quality bar for all later episodes. Mega file is `demmy_short1_fullstory_9x16_wa` (the file the owner identified). |
| Ep2 | Ocean (Challenger Deep, the water block) | Long 16:9 (91.8 s, 1280x720) | final, archived | `ep2_long_FINAL.mp4`. Upload day 2026-11-27 (Fri). Repo code: `episodes/ep2_ocean`. Commit 0d0aa61. Upload text (title, description, tags, settings): `episodes/ep2_ocean/youtube_text.txt`. Thumbnail: `THUMB` in `episodes/ep2_ocean/episode.py` (`python run.py thumb episodes/ep2_ocean --both`), 1920x1080 + 1080x1920, approved by the owner 2026-11-27. |
| Ep2 | Ocean, dive short | Short 9:16 (48.4 s) | final, archived | `ep2_short_FINAL.mp4`. Repo code: `episodes/ep2_ocean_short`. Known flaw: the water block overlaps the top of Demmy's head for about 1 s as it grows. Upload text: `episodes/ep2_ocean_short/youtube_text.txt` (YouTube Shorts + TikTok caption). Link it to the long as the related video, after the long is up. |
| Ep2 | Everest highlight clip | Clip 9:16 (25.5 s) | spare, draft only | `ep2_clip_draft_v1.mp4`, 540x960, no final render. Code: `episodes/ep2_ocean_clip`. Kept in reserve, not needed for launch. |
| Ep3 | يحصل اي لو اختفى القمر (the moon disappears) | Long 16:9 (66.9 s, 7 scenes) | strips | Trial episode to validate the framework end to end. Code: `episodes/ep3_moon` (props in `library/props_space_nature.py`, facts sourced from NASA / EarthDate / MCS). Narration audio from Main in `audio/scene1..7.wav`, `cues.json` has ambience + 15 word-timed SFX. `lint --quick` and `bodycheck` clean, 16:9 draft rendered to `output_draft/ep3_moon_draft_16x9.mp4`. Strips reviewed by the owner; no final render, nothing published. |
| Ep3 | Moon, 48 s short (all 7 facts, one line each) | Short 9:16 (53.2 s with pauses) | final, archived | Code: `episodes/ep3_moon_short`. Same 7 facts tightened to one line per scene. Every scene has its own portrait composition (see `v1..v7` in `episode.py`, plus `FOCUS` and `VPAN`), so nothing is cropped in the vertical frame. `bodycheck --vertical` clean. Vertical strips approved by the owner 2026-11-27 23:51. 9:16 draft rendered and sent 2026-11-28 00:01 (`output_draft/ep3_moon_short_draft_short_9x16.mp4`, 540x960, 30 fps, 53.2 s). Waiting for his ok before the final render; nothing published. | Backgrounds now have portrait (9:16) compositions built by the engine, not crops of the wide picture (see change history 2026-11-28 00:20); vertical strips re-rendered after that change. Backgrounds now have portrait (9:16) compositions built by the engine, not crops of the wide picture (change history 2026-11-28 00:20). Owner asked for two more fixes and a new draft: the sea band was too thin (portrait horizon 27% -> 24%, sand line in the vertical beach scenes 330 -> 390) and the parapet face under the railing in s1/s4 was a flat dark block (`wall_detail` in `episode.py`: city light over the edge, stone joints, falloff to the bottom; vertical only). New draft rendered 2026-11-28 00:39: `output_draft/ep3_moon_short_draft_short_9x16.mp4`, 540x960, 30 fps, 53.17 s, sent to Main. Waiting for his ok before the final render; nothing published. Owner's v2 notes fixed 2026-11-28 01:00: the Moon is now drawn through a sky mask (`bg_mask` + `comp(img, lay, mask=...)`), so it sits in the sky only - behind the skyline, never on the water - and the reflection starts under the horizon; the hatchlings in the turtle scene go under at the waterline with a small splash instead of standing in the sea. v3 draft: `output_draft/ep3_moon_short_draft_short_9x16.mp4` (540x960, 30 fps, 53.17 s), sent to Main. Final render 2026-11-28 01:35: `output/ep3_moon_short_short_9x16.mp4` (1080x1920, 30 fps, 53.17 s, 5.77 MB), uploaded to Mega as `YaHsalEh_LaW/2026-11-29_Sun_Ep3_Moon/Short/ep3_moon_short_FINAL_9x16.mp4` (owner approved the final and the upload; the owner uploads to YouTube/TikTok himself).
| Ep4 | Sleep short | Short 9:16 | final, archived | `ep4_sleep_short_FINAL_9x16.mp4`. Upload day 2026-12-01 (Tue). (Row added 2026-12-04 from the archive record; the original upload run did not add it.) |
| Ep5 | يحصل اي لو اليوم بقى ٤٨ ساعة (the Earth spins slower, a 48-hour day) | Long 16:9 (~72 s, 8 scenes) + Short 9:16 (same episode, both ratios) | final, archived | `ep5_day48_FINAL_16x9.mp4` + `ep5_day48_FINAL_9x16.mp4`. Upload day 2026-12-04 (Fri). Repo code: `episodes/ep4_day48` (working name; it is Ep5 in the archive). Upload text: `episodes/ep4_day48/youtube_text.txt`. Owner-approved new backgrounds: equator_storm_sky_dust_plain (scene 5), day_night_clock_split_plant (scene 7); closing tea-cup shot on scene 8. Both files re-rendered 2026-12-05 18:17 with the 9:16 ground-line fix (see change history). |
| S-A | Earth stops spinning | Standalone Sunday short | idea (agent's pick) | Offered 2026-11-27. Owner has not chosen yet. |
| S-B | Drinking seawater | Standalone Sunday short | idea | Offered 2026-11-27. Not chosen. |
| S-C | Journey to the Earth's core | Standalone Sunday short | idea | Offered 2026-11-27. Not chosen. |

| Ep8 | يحصل اي لو المية اختفت؟ (the water disappears) | Short 9:16 (44.7 s, 8 scenes) | final, archived | `2026-12-16_Wed_Water/Short/ep8_water_short_FINAL_9x16.mp4` (1080x1920, 30 fps, 44.70 s, master = the gate's chunk concatenation, no second-generation encode). Code: `episodes/ep_water_short` on branch `feat/water-short-worlds` (not merged to main: it needs `worldkit.cm.fit`, which lives on PR #3). Five new worlds (earth, earth_dry, falling_sea, ocean_dry, cargo_dry, shore), eight recorded narration lines, word-timed captions. Replaced again 2026-12-16 16:12 after a second defect: the Earth in scene 1 juddered (and scene 7 milder) because the 9:16 camera pan was computed per frame from his lowest drawn pixel, so the whole frame shifted with his breathing. Fixed in `engine/engine.py` - the camera pan and the world lift now come from the scene's median - and all 70 chunks re-rendered. This row's `ep8_water_short_FINAL_9x16.mp4` is now the **crf 17 master (38.5 MB)**; the delivery encode sits beside it as `ep8_water_short_delivery_16mb.mp4` (15.9 MB). Verified on the delivery file: per-frame difference on a background crop, max 2.8 in scene 1 (was 26.1) and 2.1 in scene 7 (was 12.2), zero spikes above 12 in all eight scenes; framing checked on the first and last frame of every scene. Earlier note: replaced 2026-12-16 13:24: the first assembly carried a torn black-and-white shape across the sky above his head in scene 6, 29.5-33 s. It was the crack layer: drawn in logical space, its far end landed in the sky and travelled with `grow`. The crack is no longer drawn in that scene. The archived file is now the delivery encode (crf 24, aq-mode=3, 17,077,935 bytes, 1,341 frames, 44.70 s) because the scene-6 chunks were re-rendered after the rest and the merge gate will not stitch chunks from two commits. Lesson and the check that catches it: `docs/KNOWN_ISSUES.md` in the Animation-studio repo - a layered element in logical space can land outside its world, and it looks like a corrupt sprite rather than an overflow. Not published. |

Notes:
- The owner said the Sunday short is a new, separate short with a new idea (not a cut of ep2). He has not picked S-A, S-B or S-C.
- Cadence (updated 2026-11-27): every long video launches with a highlight clip-short from its strongest moment, plus standalone shorts (Sunday plus one more each week).
- Known imperfections on ep2: scene 6 sway is small; in the long, the block overlaps the counter for the first 0.4 s. The ep2 audio was checked by word counts and track durations only, nobody has listened to it from the agent side.

## 2. Episodes repo convention (replaces the Mega archive)

Final videos live in the owner's private GitHub repo `bx-demmy/demmy-videos-` (note the trailing hyphen), on branch `main`. Mega is no longer used: no agent logs in to it. Token: vault item "GitHub token - episodes repo", scoped to that repo only; never write it anywhere.

```
demmy-videos-/
  YYYY-MM-DD_Day_EpX_Topic/        one folder per upload day and episode
    Long/                          final long video, if any
    Short/ or Short_<Name>/        final short(s)
  PRODUCTION_LOG.md                copy of this file, kept at the root
  README.md
```

Rules:
- Folder name: upload date, three-letter weekday (Mon, Tue, Wed, Thu, Fri, Sat, Sun), episode number, topic. Example: `2026-11-27_Fri_Ep2_Ocean`.
- Each subfolder holds only the final video. No drafts, no scratch renders.
- Standalone shorts get their own day folder, for example `2026-11-29_Sun_S1_<Topic>`.
- Plain commits, no Releases (the videos are under 2 minutes; each file must stay under 100 MB or GitHub rejects it).
- The repo is private. Never make it public or add collaborators without the owner's ok.
- When a new episode or short is finalized, add its folder and update this file in the studio repo and the copy in the episodes repo. After pushing, check each uploaded file's size against the original.

Current archive:

```
demmy-videos-/
  2026-11-25_Wed_Ep1_Gravity/Short/      demmy_short1_fullstory_9x16_wa.mp4
  2026-11-27_Fri_Ep2_Ocean/Long/         ep2_long_FINAL.mp4
  2026-11-27_Fri_Ep2_Ocean/Short_Dive/   ep2_short_FINAL.mp4
  2026-11-29_Sun_Ep3_Moon/Short/         ep3_moon_short_FINAL_9x16.mp4
  2026-12-01_Tue_Ep4_Sleep/Short/         ep4_sleep_short_FINAL_9x16.mp4
  2026-12-04_Fri_Ep5_Day48/Long/          ep5_day48_FINAL_16x9.mp4
  2026-12-04_Fri_Ep5_Day48/Short/         ep5_day48_FINAL_9x16.mp4
  2026-12-09_Wed_Ep6_Electricity/Short/   ep6_electricity_FINAL_9x16.mp4, ep6_electricity_cover_9x16.png
  2026-12-09_Wed_Ep6_Electricity/         ep6_electricity_script.md
```

History: until 2026-11-29 the archive was on the owner's Mega account (same folder layout). Mega locked the account for a suspicious login (probably our server logins, not confirmed), so it was dropped.

## 3. Rules for agents working in parallel

1. Before starting, read this file and `docs/STYLE_GUIDE.md`. Take an idea by writing your name or task next to its status so two agents do not build the same thing.
2. Commit this file together with the work it describes.
3. Do not publish, share links, or change anything on the owner's accounts without his explicit ok.
4. Report to Main in Arabic with plain honesty about what is and is not verified.

## 4. Change history

- 2026-11-27: file created (ep1, ep2, spare clip, three Sunday-short ideas, Mega convention).
- 2026-11-27 18:20: upload text added for ep2 long and dive short (`youtube_text.txt` in each episode folder); log notes updated. Nothing was published by an agent; the owner uploads from his own account.
- 2026-11-27 18:25: ep2 thumbnails built with the studio's own `thumb` tool (16:9 and 9:16), checked at full size and at 320x180 / 168x94. Owner approved making it; agent still never uploads.
- 2026-11-27 23:44: vertical (9:16) layout became a studio feature: `FOCUS` per scene, `VPAN` (sideways window drift, 0 = steady), and a portrait version of every scene (`v1..v7`). Engine change is inside the vertical path only; the 16:9 output was checked pixel-identical on 7 scenes (0 differing pixels), `selftest --quick` and `doccheck` pass. `run.py bodycheck` is now a command and takes `--vertical` (joints mapped into the 1080x1920 frame, vertical caption band, fades to black skipped).
- 2026-11-28 01:35: ep3_moon_short final rendered (9:16, 1080x1920, 30 fps, 53.17 s) after the owner approved v3, and uploaded to his Mega account into `YaHsalEh_LaW/2026-11-29_Sun_Ep3_Moon/Short/` (private folder, no share link). The upload used the "Mega login" vault item after he allowed sandbox use; the temporary credential files were deleted right after. Nothing was published by an agent: he uploads to YouTube and TikTok himself.
- 2026-11-28 01:00: sky elements can no longer land on buildings or water. `art.sky_mask(name, w, S, tall)` renders a background twice (foreground skipped through the new `NOSKY` flag) and returns 255 where it is sky; `engine.bg_mask(name, px, py, zoom, base)` crops that mask exactly like `bg()`; `comp(img, lay, mask=...)` composites a layer through it. `city`, `sea`, `street`, `side` skip their foreground when `NOSKY` is set (other backgrounds return an all-sky mask). `lint` warns when a vertical scene draws `moon`/`sun`/`moonpath` without a sky mask. 16:9 is untouched: the mask is only used where a scene asks for it and the 16:9 scenes were not edited. Also in this change: the ep3 short's moons are masked and repositioned, its reflection starts under the horizon, and the turtle scene hides each hatchling at the waterline with a splash.
- 2026-11-28 00:20: vertical backgrounds are composed, not cropped. `bg()` builds a portrait background for the 9:16 frame (`art.make(name, w, tall=True)`, a `TALL` flag inside the art functions). `city`, `sea`, `street` and `side` got a real portrait composition (own horizon, narrower and shorter skyline, glow/clouds placed for a tall frame); `stars, sky, earth, sun, nebula, room, office, desert, forest, stadium, hospital` were looked at in 9:16 and listed as `art.TALL_OK` (adapt by aspect only). `lint` now warns when a vertical episode uses a background reviewed in neither set. 16:9 output checked pixel-identical (all 8 reference frames exact, `selftest --quick`); the 8 vertical reference frames were re-baselined with `selftest --update` because the portrait backgrounds are the intended new look. Also `timing.build` prints its per-file line to stderr so `--json` reports stay parseable.
- 2026-11-28 00:02: the studio's checks are usable by an external agent: `bodycheck --json` and `lint --json` print one report object (scene, time, frame, issue, hint) and exit 1 when something is wrong; `SKILL.md` section 10 has the loop (build -> lint --json -> bodycheck --json -> fix -> re-check) and `AGENTS.md` points at it. The model-driven autofix loop was removed on the owner's request.
- 2026-11-29 02:55: spec words, step 3. `spec-import episodes/<name> --words` turns any episode.py into words plus named `block` code (ep1, ep2, ep2_short, ep2_clip, ep3, ep3_short all rebuild pixel-identical; about 90% of statements are words). New words: `sip`, `subscribe`, `block`, and one word per effect/motion helper (`punch`, `shake`, `particles`, `flicker`, `spotlight`, `rays`, `blur_bg`, `motion_blur`, `follow`, `flash`, `walk`); each is a plain call with the engine's own defaults (checked identical to the direct call, 16:9 and 9:16). Existing code untouched.
- 2026-11-29 01:41: spec words, step 2. All 7 scenes of ep3_moon_short, in 16:9 and in 9:16 (new scene key `do_v`, the vertical layout as its own word list), are written as words and rebuild pixel-identical (84 frames, 0 differences). New: `layer` takes `mask: "bg"` (keeps sky objects off buildings and water), macros `dashes_diag`, `turtles_beach`, `sun_rises`, `tide_gauge_v`, `antenna_glow_small`; scene keys `tin`/`tout` (transitions), episode keys `caption_style`/`font`; `spec words` lists every layer item, macro, picture function and choice from the code; optional `json-repair` fallback for broken spec.json (prints, keeps spec.json.bak). Engine drawing code untouched. Still raw: ep1, ep2 and their short/clip versions, ep3_moon (long), side poses and walking.
- 2026-11-29 01:36: restore point: git tag `pre-spec-framework` = `af93ce2` (main untouched, spec work only on branch `scene-spec`); how to go back is in `docs/ROLLBACK.md`.
- 2026-11-29 01:20: spec words, step 1: `engine/words.py` registry (raw, let, bg, look, layer, pose, place, text, call, vignette, finish; `when`; `@word` timing; spec-level `words`), floor and object placement per background (`FLOOR` in spec.py, overlap check), SKILL.md rules 13 (every episode has its own character) and 14 (no word for it: make one). ep3_short 16:9 converted to words, pixel-identical (`60eabb2`).
- 2026-11-29 00:55: scene spec framework (`engine/spec.py`, `python run.py spec episodes/<name>`, `docs/SPEC.md`, `templates/spec_example/`). A small model writes `spec.json` (pose, face, background, line, title, number, grade, particles, hop, shake, sfx); the framework writes `episode.py` and `cues.json`, runs the full lint and bodycheck in 16:9 and 9:16, and prints short per-scene errors with did-you-mean names. Engine drawing code untouched. Covers plain episodes only; custom props and motion (like ep3) still need hand-written scenes.
- 2026-11-29 00:20: `lint` saves and restores the render state around its smoke render, which removed false "covered by something" errors (`af93ce2`).
- 2026-11-29 00:10: SKILL.md section 10 requires a FULL lint (no --quick) before saying done (`615c65e`).
- 2026-11-29 06:00: short "what if we do not sleep 3 days" (episodes/sleep_short, 8 scenes, 9:16, spec framework, draft preview only, not published, episode folder not committed).
- 2026-11-29 21:35: section 2 rewritten: archive moved from Mega to the private episodes repo `bx-demmy/demmy-videos-` (folders, no Releases). Agents no longer log in to Mega.
- 2026-12-05 18:17: Ep5 Day48 both files replaced with the ground-line fix. Every 9:16 background now puts its own horizon at 0.59 of the frame height (spec `floor_override`; city_ground, wall_calendar, day_night_clock_split_plant), so Demmy and his shadow stand on the ground line at y=1141 of 1920 and the caption band (starts 1253) no longer crosses his legs. The 16:9 keeps its registered floors and is re-rendered with the same code. 9:16 16,842,813 bytes, 16:9 8,515,230 bytes, both 72.006 s, 30 fps. Nothing was published by an agent.

- 2026-12-09 21:38: Ep6 "يحصل إيه لو الكهربا قطعت" archived as he uploaded it: the 9:16 Short (4,329,492 bytes), the cover that went with it (461,025 bytes) and the script. Folder `2026-12-09_Wed_Ep6_Electricity`, no Release. Nothing was published by an agent; he uploaded the Short and the cover himself.
