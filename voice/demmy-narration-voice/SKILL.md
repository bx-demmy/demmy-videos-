---
name: demmy-narration-voice
description: Write scene narration for the "يحصل اي لو" Demmy Studio channel the way the owner approved it, and prepare it for Google Gemini TTS (voice Sadachbia, one request per scene, a per-scene style line, inline expression tags). Use when asked to write, edit or split narration text or a script, to prepare scene text and style lines for voice generation, or to explain how episode narration audio is made.
---

# Demmy narration: how we write a scene and how we voice it

Based on the first episode (`ep1_gravity`, the bar the owner set), the studio `docs/STYLE_GUIDE.md`, and the ep3 scripts. Exact recorded settings and all 8 ep1 scene blocks, verbatim: `ep1_gravity_voice_settings.txt` (same folder). This file builds no model and runs no tool. You write the text and style lines; a human or the main agent runs the voice generation.

Labels: **Rule** = written in `docs/STYLE_GUIDE.md` or the repo `SKILL.md`. **Observed** = what ep1/ep3 scripts actually do (copy it, but it is a pattern, not a written rule). **Verified** = copied from the recorded generation commands of 24 Nov 2026 (ep1) and 27 Nov 2026 (ep3). **Unverified** = said so.

## Voice quick card (read this first, every time)

**All voice work for this channel MUST follow this skill.** Do not improvise a different voice, model or style.

| Item | Value |
|---|---|
| Voice name | **Sadachbia** (Google Gemini prebuilt voice, male, "Lively"). Always. Never changed mid-episode |
| Model | Google Gemini Flash TTS, run through our `tools speak` tool. The tool's own guide calls it "Gemini 3.8 Flash TTS". The tool's JSON output has a `model` field that was NOT recorded for ep1, so the exact version is unverified. Record it on the next generation |
| Language | Egyptian colloquial Arabic in Arabic script (auto-detected) |
| Requests | One request per scene |
| Style line, energetic (default, ep1) | One line per scene, always starting `Energetic Egyptian Arabic storyteller`, then the scene's mood (section 7 table) |
| Style line, calm (ep3 option) | `Egyptian Arabic colloquial storyteller for an animated explainer, natural and calm, curious tone, no exaggeration, no long pauses inside the sentence.` used for ALL scenes, no tags |
| Tags | `<gasp>` `<laugh>` `<short pause>` are proven. 0 to 2 per scene (section 6) |
| Parameters | none: no speed, pitch, temperature or seed |
| Output | WAV 24 kHz mono, `audio/sceneN.wav` |
| Command shape (verified, ep1) | `tools speak --voice Sadachbia --json --instructions "<style line>" --text-stdin` with the scene text on stdin |

If the owner asks for a different voice or style, change it only on his explicit say-so and record the change here.

## 0. Read first

- Never publish anything. Narration is one input of the episode; the rest is in the repo `SKILL.md`.
- Do not invent facts (rule). Keep source URLs for every number, to report to the owner.
- Every episode has its own story and jokes (rule 13). Ep1's scenes below are examples of HOW, not text to reuse.

## 1. How we write the scene text

1. **Egyptian colloquial, spoken.** Write the way a friend tells a story: `ديمي ماشي رايح شغله`, `بمزاجي`, `مش`, `هتتطلق`, `كورة`, `الضلمة`. No formal Arabic, no stiff or AI-sounding phrasing (rule: STYLE_GUIDE section 4, SKILL.md rule 11). Read it aloud in your head; if you would not say it to a friend, rewrite it.
2. **Short sentences.** Rule: short sentences. Observed in ep1: 4 to 8 sentences per scene, usually 5 to 15 words each. Break a long fact into a statement plus a short follow-up or a question (`والهوا اللي بنتنفسه؟`).
3. **Numbers the voice reads right** (rule). Write numbers as words when the digits might be misread (ep1: `ألف وستمية كيلومتر في الساعة`). Ep3 used digits for short clean figures (`٣٨٤ ألف كيلومتر`, `٣.٨ سنتيمتر`). Prefer words in the long form.
4. **Demmy is the hero.** Facts are told through what happens to him (`ديمي هيحس إن الدنيا بقت خفيفة أوي`), then the science fact. Observed in ep1.
5. **One idea per scene.** One fact and, at most, one joke. A scene that tries two jokes gets slow and cluttered.
6. **Nothing but the spoken words** goes in the text field: no scene numbers, labels, notes, speaker names or stage directions. Only tags (section 6).
7. **Ending lines:** the Arabic call to action is `اشترك واكتب: يحصل إيه لو إيه الجاية؟` (ep3) / `لو عجبتك الحلقة، اشترك، واكتب لنا في التعليقات: يحصل إيه لو إيه الجاية؟` (ep1).

## 2. Structure: hook, then reveal, then escalate, then land

Observed in ep1 (8 scenes) and ep3 (7 scenes):

| Beat | What the scene does | ep1 example |
|---|---|---|
| Hook | Normal moment with Demmy, then the "what if" hits. In a Short the question is asked in the first line | Scene 1: 7 AM, tea, then `وفجأة الجاذبية تختفي` |
| Funny first consequence | The first visible, silly result, told through Demmy | Scene 2: his legs leave the ground, he floats above the buildings |
| Reveal | The real science, stated clearly with one number | Scene 3: Earth spins about 1600 km/h at the equator, gravity is what holds us |
| Escalate | Each next scene is bigger or more absurd than the last, one new thing per scene | Scenes 4 to 6: sea, cars, the cat; the air; Earth leaves orbit and the Sun falls apart |
| Dark punchline | Dry, short, with a beat before the last joke | Scene 7: `الأرض هتتفكك قبل ما ديمي يخلص كوباية الشاي بتاعته` |
| Relief and wrap-up | It was only a question, Demmy is safe, ask for subscribe and comments | Scene 8 |

Rule for Shorts: the long episode is the master; a Short is consecutive scenes plus a short-only closing line, and must feel standalone (STYLE_GUIDE section 4). Ep3 Short: a question first line, one fact per scene, the CTA last.

## 3. Writing for the picture (where the visual joke and physical logic go)

The animator ties every gag to a spoken word (`word_time(scene, "word")`) and aims for about 3 beats per scene (rule, STYLE_GUIDE section 2). So when you write:

1. **Put the joke or key image on a concrete word late in the sentence**, so the picture can land on it: `وقطة الجيران طايرة جنب ديمي، وباصة له كأنه هو السبب.` Do not bury it in the middle of a subordinate clause.
2. **Give each scene a visual moment**, an action word the animator can show (`سابت الأرض`, `اتفرد`, `بيحضن الرصيف`), not only abstract statements. About 3 such moments per scene, and no long stretch of pure explanation (dead time over 1.5 s is flagged).
3. **Jokes need logic** (rule). Props belong to the setting: the tea cup is only on the beach in ep2, and worked in ep1 only because there was no gravity. Do not write a gag that needs an object that does not belong in the place, or that breaks physics (swimming upright, standing on water, a prop underwater).
4. **No floating icons or extras** (no arrows, stars, hearts): the object itself tells the story. Write the joke into the words and the object, not into a symbol.
5. **Outro:** calm. Ep2 decision: he drinks tea, no cheering, no waving at the camera, no hearts. The call to action stays in the narration.
6. If a gag needs a new object, propose one that fits the setting and show it to the owner first; do not assume.

## 4. Scene length targets

| Version | Observed words per scene | Observed audio | Notes |
|---|---|---|---|
| ep1 energetic (8 scenes) | 17 to 33 words (about 2 words per second including pauses and laughs) | 8.1 to 15.6 s per scene, about 100 s total | Long-form pace, room for tags |
| ep3 calm Short (7 scenes) | about 13 to 20 words | 5.7 to 7.8 s per scene | One fact per scene |
| ep3 calm long (7 scenes) | not measured | 8.1 to 10.9 s | |

Target (observed, not a written rule): 7 to 16 s per scene for a long episode, 5 to 8 s per scene for a Short. Check the real duration after generation; the pacing of the video follows the audio, so a scene longer than 16 s needs splitting.

## 5. Fixed voice settings (verified for ep1)
| Setting | Value |
|---|---|
| Voice | `Sadachbia`, same in every scene, never changed mid-episode |
| Requests | ONE request per scene. Never the whole script in one request |
| Style (instructions) | one line per scene, see section 7 |
| Text | the Arabic scene text with inline tags, sections 1 and 6 |
| Extra parameters | none: no speed, pitch, temperature or seed was set |
| Output | WAV, 24 kHz mono, saved as `audio/sceneN.wav` (N from 1) |
| Language | Egyptian colloquial Arabic, written in Arabic script. The model detects it. Do not ask for an accent in English |

Unverified: the exact model version (the internal guide says Gemini Flash TTS), whether the tool adds hidden instructions, and whether AI Studio's Style field behaves exactly like the tool's instructions parameter.

## 6. Expression tags

Tags are momentary vocal events, not moods. Use them SPARSELY: 0 to 2 per scene, many scenes with none. Always English, always in angle brackets, never spaced out or translated. Do not use sound effects (doors, music); SFX come from `cues.json`.

| Tag | What it does | When to use | Where to put it | Status |
|---|---|---|---|---|
| `<gasp>` | sudden intake of breath | a shock, something vanishes | right before the surprising word or phrase: `وفجأة <gasp> الجاذبية تختفي` | used in ep1 scene 1 (verified) |
| `<laugh>` | a short laugh | the joke has landed, comic panic | at the END of the funny sentence: `... بمزاجي! <laugh>` | used in ep1 scenes 2 and 4 (verified) |
| `<short pause>` | a short beat of silence | before a punchline, after a dark line | between the setup and the punchline, after the full stop: `... يوم كامل. <short pause> الأرض ...` | used in ep1 scene 7 (verified) |
| `<long pause>` | a longer silence | a dramatic stop, rarely | at a scene's turning point | listed in the guide, not used in ep1 (unverified) |
| `<sigh>` | a sigh | tired, relieved, resigned | start of the sentence it colours | listed, not used in ep1 (unverified) |
| `<breath>` | an audible breath | before a long or tense sentence | before the sentence | listed, not used in ep1 (unverified) |
| `<cough>` | a cough | an awkward moment | where the cough happens | listed, not used in ep1 (unverified) |
| `<whispering>` `<excited>` `<curious>` `<serious>` `<trying not to laugh>` | a shift in delivery from that point | one clear shift inside a scene | at the start of the sentence that shifts | listed in the guide, not used in ep1, effect in Arabic not tested (unverified) |

Rules: at most one tag of the same kind per scene; a tag stands next to the word it affects, never alone on a line; if a take sounds overacted, remove tags first.

## 7. Style line and how it pairs with the text

Pattern (verified): `Energetic Egyptian Arabic storyteller` + a comma or a verb + the scene's emotion in one short English phrase. One line per scene, written in English.

Good style lines describe a playable situation, not stacked adjectives ("amused, vivid, the flying cat lands the joke" beats "happy, fun, engaging").

### Mood recipes (ep1 lines, verified verbatim)

| Scene mood (role in the story) | Style line used in ep1 |
|---|---|
| Opening | Energetic Egyptian Arabic storyteller opening a funny science video: casual, morning-lazy at first, then a sudden dramatic turn when gravity vanishes. |
| Comedic panic | Energetic Egyptian Arabic storyteller, comedic panic rising: Demmy floats above the buildings yelling that this is not on purpose. |
| Serious-but-playful | Energetic Egyptian Arabic storyteller turning serious-but-playful: the scary physics reveal, dramatic and clear. |
| Absurd picture | Energetic Egyptian Arabic storyteller painting an absurd funny picture: amused, vivid, the flying cat moment lands the joke. |
| Ominous but funny | Energetic Egyptian Arabic storyteller, ominous but still funny: the air escaping to space, a lightheaded joke at the end. |
| Cosmic awe | Energetic Egyptian Arabic storyteller, cosmic scale drama: Earth leaving orbit, the Sun falling apart, awe mixed with dread. |
| Dry punchline | Energetic Egyptian Arabic storyteller delivering the dark punchline dryly, with a beat before the tea joke. |
| Warm wrap-up | Energetic Egyptian Arabic storyteller, warm relieved wrap-up: grateful hug to the sidewalk, then a friendly call to subscribe and comment. |

For a new episode keep the opening words and the structure, and replace only the scene-specific part after the colon with this episode's own situation (rule 13: do not copy ep1's jokes).

Generic template: `Energetic Egyptian Arabic storyteller, <mood>: <what happens in this scene and the one thing the delivery must land>.`

### How a scene's text pairs with its style line

1. Each scene gets ONE style line and ONE text, generated as one request (section 5).
2. The style line says what the scene must FEEL like and name the one thing the delivery must land (the joke, the scare, the beat before the punchline). The text carries the words. Do not repeat the style inside the text.
3. Build the line from the scene's role in section 2: hook scene gets the Opening recipe, a funny consequence gets Comedic panic, the science reveal gets Serious-but-playful, a silly image gets Absurd picture, and so on. Keep the opening words `Energetic Egyptian Arabic storyteller`.
4. Tags support the style line, they do not replace it: if the style line says "a beat before the tea joke", the text has `<short pause>` at that exact spot.

## 8. Worked examples from ep1 (verified verbatim)

### Example A: scene 1, the hook (about 13.6 s)
STYLE: Energetic Egyptian Arabic storyteller opening a funny science video: casual, morning-lazy at first, then a sudden dramatic turn when gravity vanishes.
TEXT: الساعة سبعة الصبح، وديمي ماشي رايح شغله زي كل يوم، ماسك كوباية الشاي وهو نص نايم. وفجأة <gasp> الجاذبية تختفي. من غير إنذار، ولا حتى رسالة على الواتساب.

Why it works: a calm normal start (long relaxed sentence), then `وفجأة` as the turn with one `<gasp>` right before the key phrase, then a short joke line to finish. One tag.

### Example B: scene 4, the absurd picture (about 12.2 s)
STYLE: Energetic Egyptian Arabic storyteller painting an absurd funny picture: amused, vivid, the flying cat moment lands the joke.
TEXT: البحر هيبقى كور ميه ضخمة طايرة في الهوا. العربيات والكراسي والغسالات هتطلع فوق. وقطة الجيران طايرة جنب ديمي، وباصة له كأنه هو السبب. <laugh>

Why it works: three short sentences, each one a picture the animator can show, the biggest first and the joke (the cat blaming Demmy) last. The `<laugh>` is at the END, after the joke has landed. One tag.

### Example C: scene 7, the dark punchline (about 8.1 s)
STYLE: Energetic Egyptian Arabic storyteller delivering the dark punchline dryly, with a beat before the tea joke.
TEXT: وبصراحة؟ الحقيقة المرة إننا مش هنعيش يوم كامل. <short pause> الأرض هتتفكك قبل ما ديمي يخلص كوباية الشاي بتاعته.

Why it works: the shortest scene (17 words), a blunt setup, `<short pause>` after the full stop, then the callback to the tea from scene 1. A callback joke needs the object to appear earlier in the episode.

### Example D: scene 2, comic panic (about 10.4 s)
STYLE: Energetic Egyptian Arabic storyteller, comedic panic rising: Demmy floats above the buildings yelling that this is not on purpose.
TEXT: أول حاجة حصلت إن رجل ديمي سابت الأرض. وبعد ثانيتين كان فوق العمارات، وبيزعق: يا جماعة، أنا مش عامل كده بمزاجي! <laugh>

The other ep1 scenes (3, 5, 6, 8) are in `ep1_gravity_voice_settings.txt`.
 (secondary, ep3 "Moon", verified)

For quieter episodes: ONE fixed style line for all scenes, and no tags:

`Egyptian Arabic colloquial storyteller for an animated explainer, natural and calm, curious tone, no exaggeration, no long pauses inside the sentence.`

Same voice, same one-request-per-scene, same WAV output. Do not mix it with the energetic recipe in one episode unless the owner asks.

## 10. What you hand over

For each scene give the human, in order: scene number, the style line, the text with tags. Example block:

```
SCENE 2
STYLE: Energetic Egyptian Arabic storyteller, comedic panic rising: <situation>.
TEXT: <Arabic text with tags>
```

Then the audio comes back as `audio/scene1.wav` ... `sceneN.wav`; run `python run.py lint episodes/<name>` as in the repo `SKILL.md`.

Consistency (partly unverified): keep the voice and style lines identical between takes and change one thing at a time; generating 2 to 3 takes per scene and keeping the best is normal; regenerating one scene does not affect the others. A low temperature may help if the interface offers one (our tool never set it). Free-tier limits were reported as roughly 3 requests a minute and about 10 a day (unverified, from a forum).

## 11. Unverified (do not state these as facts)

- The exact model version behind the generation tool, and whether it adds hidden instructions.
- That AI Studio's Style field behaves exactly like the tool's instructions parameter.
- How the tags other than `<gasp>`, `<laugh>` and `<short pause>` sound in Egyptian Arabic: they are listed in the internal speaking guide, never used in an episode.
- The words-per-second and seconds-per-scene targets: measured from ep1 and ep3, not a written rule.
- Whether the published ep1 video used exactly the recorded WAV files.
