# Blockhaven Shorts: handoff for a new chat

Read this first, then read the Hive Notes vault (the project's memory) before doing anything.

## Owner's standing rules
- 2026-12-12 OWNER: STOP all loops. Do NOT keep making Shorts on your own; make only the videos the owner asks for, then stop. (The old "keep going until tokens run out" rule is cancelled.)
- Do NOT post anything to YouTube until the owner says "post". Save every finished Short with title, description and hashtags.
- Genres in rotation: scary, funny, underdog, superpower, heartwarming. Mostly original; inspiration allowed.
- No two stories the same (similar is fine). Check the Hive note "Story Log" before writing; add every new story to it.
- Quality over speed: preview every story, review every finished Short, fix bad shots and re-render.
- Stories must be detailed and complex, with a strong hook, progression, twist and payoff. Busy, detailed backgrounds, lots of expressions, fast cuts.
- Learn from YouTube analytics (Windsor.ai connector, account "blockhaven") once videos are posted.
- When the chat gets long, start a new chat in this repository and continue from this file and the Hive notes.

## Memory
- Hive Notes vault: https://hivenotes.omgusername332.workers.dev (API guide at /llms.txt). The bot key is a saved network credential of the "blockhaven-videos" cloud environment; send `Authorization: Bearer proxy-injected` and the proxy replaces it. Helper: `python3 pipeline/hive.py get "Story Log"`.
- Key notes: "Blockhaven" (overview + all owner instructions), "Story Log", "Art Style", "YouTube Upload Pipeline", character notes.

## Pipeline (pipeline/)
- `setup.sh`: installs three.js, Kokoro TTS, downloads voices from Hugging Face (hosts allowed in the environment).
- `stories/NNN-name.json`: one story = scenes with set, text (narration; *word* = emphasis), actors, props, crowd, cam/shots.
- `tts.py` voices each scene (Kokoro am_michael, speed 1.16) and sets scene durations.
- `make_video.js` renders 720x1280 frames with headless Chromium + three.js (`engine.html`).
- `finish.py` adds word-by-word lime captions (ASS), music and voice; outputs out/NNN/final.mp4 (1080x1920).
- `preview.js` renders 2 frames per scene into out/NNN/preview.jpg for framing checks.
- `run_queue.sh` voices + renders + finishes every story without a final.mp4 and copies to /home/user/youtube/queue.
- `build_page.py` + `queue_page.html`: the private queue page (Claude artifact "Blockhaven Shorts queue", https://claude.ai/artifact/JqmaDFhovqMfF2NjJFsztR).
- `meta.json`: titles, descriptions, hashtags per story number.

## v3 long stories (owner request: 90-150 s, multi-act, ~2 s cuts)
- Write stories as Python in `pipeline/story_src/NNN.py` using `pipeline/sb.py` (Story, A actor, P prop, CR crowd, H HUD badge with `{n}` counters, CARD title cards, FX overlays, cam). Run `python3 story_src/NNN.py` to write `stories/NNN-slug.json` + meta.json, then `python3 tts.py NNN-slug`, `node preview.js NNN-slug` (contact sheet in out/), `node dbg.js NNN-slug t1,t2,...` (frames at exact times -> scratchpad dbg.jpg, prints camera).
- Common mistakes: P(type, x, y, z) (y is height!); positional actors/props must come before keyword args; camera inside walls/props (the auto close-up checks actors and room walls, not props); actor y is the feet, heads are ~4.75 above.
- Rendering: append story numbers to `pipeline/pending.txt`; `pipeline/daemon.sh` renders them in order (after the first queue). `worker2.sh NNN...` renders in parallel (no throughput gain, CPU bound ~4.4 fps total).
- Review: `python3 review.py NNN-slug` -> out/NNN/review.jpg + loudness; `python3 sheets.py out.jpg A B` stacks sheets.
- Queue pages: page 1 (https://claude.ai/artifact/JqmaDFhovqMfF2NjJFsztR) is FULL with 001-021. New Shorts go to queue page 2 (pipeline/queue_page2.html; https://claude.ai/artifact/PjERLnf72W4UpTHX35j3qN). `python3 build_page.py` writes queue.json for page 2 (excludes page1.json entries, keeps page2.json), `./pagecopy.sh NNN...` makes <14 MB 720p page copies in the scratchpad pub/ folder, then publish queue_page.html to the artifact with those files (page files max 15 MB each). Masters (1080p) stay in /home/user/youtube/queue and out/.

## Posting (only when the owner says "post")
Commit the mp4 to this public repo, then Windsor.ai `upload_video` on account 176921 with video_url
`https://raw.githubusercontent.com/omgusername332-ai/blockhaven-videos/main/NNN.mp4`, made_for_kids false, privacy public, category 1.
Already posted once: https://www.youtube.com/watch?v=1wASU-SZUuk (old version of story 1, no voice).


## Posting (owner said "post" on 2026-12-10)
- Windsor.ai free plan allows only **1 YouTube upload per day** (resets midnight Pacific). Paid Basic plan = 100/day.
- Queue + log: `pipeline/posting.json`. OWNER POSTS MANUALLY from the queue pages (said "ill post them" 2026-12-10). Do not upload unless asked again; keep adding approved Shorts to queue page 2.
- Owner (2026-12-10): make MORE SUPERNATURAL videos; owner will post them later. Do not post unless asked again.
- Posted: 002 https://www.youtube.com/watch?v=NL1A_lBJiJQ (2026-12-10). 001 remake not posted (old 001 already up).
- New approved videos: copy master to repo root as NNN.mp4, commit, append NNN to `queue`.

## ROBLOX STYLE — the only style (owner, 2026-12-12: "forget all previous stuff")
Every older model/look note (v4 chunky toys, v5, v6 avatar, v6.1, v7 hair/street notes, Hero/Grandpa/Shadow designs) is retired.
Copy the look of the owner's Roblox story reference videos (made in Roblox Studio). Match these points:

**Characters (classic R6 Roblox avatars)**
- Blocky R6 body: torso 2x2x1, arms and legs 1x2x1 flush against the torso, no elbows/knees, hands are the bottom of the arm.
- Head: short rounded cylinder (classic Roblox head), a bit narrower than the torso is tall; neck hidden.
- Skin: classic Roblox tones (light orange #f5c99b, nougat #cc8e69, brown #8a5a3c, pale #f8d9c0, and the bright yellow #f5cd30 for the "noob" look).
- Faces: classic Roblox face decals, thin black lines and dots: small oval eyes + thin smile, plus frown, open "O" mouth,
  angry brows, worried brows, grin with teeth, crying, red glowing eyes for creepy. No pupils/highlights, no blush.
- Clothes: classic shirt/pants templates WITH baked shading: soft dark fold lines and wrinkles, side shadows, ribbed cuffs
  and hem on sweaters, knit/denim/plaid fabric texture, seams, hoodie strings + pocket, small logos, jeans with highlight
  and creases, two-tone shoes with white soles. Never flat untextured colour.
- Hair: Roblox UGC hair meshes: chunky layered anime clumps (spiky blue/brown boy hair, swoopy side fringe, long layered
  girl hair with strands, buns), strand lines painted in, a glossy highlight band. Hair sits ON the head, never through it.
- Accessories: scarves, caps, beanies, glasses, backpacks like real avatar items.
- Material: Roblox SmoothPlastic (smooth, slightly glossy, no metal).

**Animation (Roblox default animation pack, then smoothed)**
- Walk: legs swing about +-45 deg, arms swing opposite, slight bob; idle: gentle breathing sway; actions are short R6
  emotes (wave, point, cheer, cross arms, sit, hug, scared, cry). Snappy but eased, never frozen.

**Lighting (Roblox "Future" lighting)**
- Day: bright saturated blue sky gradient with puffy white clouds, strong white sun, crisp shadows, light bloom, high
  ambient so nothing is muddy. Night: deep blue moonlit ambient (still readable), warm lamp/window glow pools, stars, moon.
  Interiors: bright, clean, evenly lit (plain painted walls, white trim, wood floors), even at night.

**Worlds (Brookhaven / Bloxburg-style towns)**
- Siding houses with white trim, porches with railings, picket fences, cobblestone or asphalt streets with sidewalks,
  Victorian lampposts, round bright trees, real grass, schools of red brick, simple shops; props are clean low-poly Roblox parts.

**Camera / edit**
- Wide lens close to the actors (fov ~60-70, low or eye-level, slight handheld drift), a cut every 1.5-2.5 s,
  frequent face close-ups, over-the-shoulder shots, a few top-down or dramatic low shots.
- Captions: short lowercase phrases at the top, white bold with black outline.

**Story / voice** (unchanged): first-person suspense recipe, female AI narrator (Kokoro af_heart, speed ~1.1, pitch ~185 Hz
like the refs), character lines `<<voice~semitones@actorId|line>>` so only the speaker's mouth moves.

**Engine tools for this style** (st.v = 8): anims idle talk walk run sneak wave point cheer clap crossarms hips shrug nod
headshake knock peek lookaround listen nervous scared shiver flinch gasp hidefce cry hug sit sitbed kneel sleep stop beckon reach.
Actor timing: `toAt=[u0,u1]` (walk only in that part of the scene), `ryTo` + `turnAt=[u0,u1]` (smooth turn), `animAt=[[sec, anim, face]]`.
Lip-sync: tts.py writes `speech` per scene from `<<voice~pitch@actorId|line>>`; only that actor's mouth moves.

## Review step (owner request 2026-12-11): before rendering any story, have a separate Claude agent review it
Spawn a general-purpose agent that reads the story_src file + out/NNN/preview_s.jpg and HANDOFF style notes, scores it and lists concrete fixes; apply fixes, re-preview, then render. Reviewer's rules:
1. If the narration names it, it must be visible in that frame (props, characters, the gag). Check previews for it.
2. Write the hero's flaw first and the exact climax line where it flips. Narrator is "I" with a fixed v4 look.
3. One running visual gag in ~80% of shots, as a visible object (name tags, clock, ghost behind the hero), not only a HUD number.
4. No black/white-out/back-of-head frames; dark scenes get a candle/torch; FX must not cover the face on the key beat; text props readable at phone size (<=3 lines, big).
5. First 3 seconds state the weird premise as a first-person fact; every shot gives someone an action verb (carry, hold, throw, sneak, hug).

## No z-fighting (owner request 2026-12-11)
Engine now uses logarithmicDepthBuffer and camera near .25 / far 400. When placing props, never put two surfaces in the same plane: decals/signs/tags/windows sit >= 0.03 in front of the surface they are on, stacked boxes must not share faces, a prop on a table needs y = table top + half its height (+0.01). Check close-ups in dbg frames for flicker/striping before rendering; the reviewer agent should flag it too.

## Story workflow (one video at a time, only when the owner asks)
1. Write `pipeline/story_src/NNN.py` (v5 recipe above). Use the per-story `cam(..., k=1.3)` wrapper (pulls manual cameras back; portrait is narrow) and `scam` (k=1) for stage shots.
2. `python3 story_src/NNN.py && python3 tts.py NNN-slug && node preview.js NNN-slug`, look at out/NNN/preview_s.jpg, fix, then spawn the reviewer agent (rules in "Review step"), apply fixes, check key beats with `SCR=... node dbg.js NNN-slug t1,t2`.
3. Queue render: `./rq.sh NNN-slug` (waits for running renders). Chain after a specific one: `until grep -q RENDER_END out/PREV/render.log; do sleep 15; done; ./rq.sh NNN-slug`. Render ~3 fps at 720p (a 2-min Short ~20-25 min).
4. After RENDER_END: `python3 review.py NNN-slug` (look at review.jpg), then `python3 pub2.py NNN-slug` (720p copy + queue.json in scratchpad pub/, updates pipeline/page2.json), copy final.mp4 to repo root NNN.mp4, append to posting.json queue, publish_files to queue page 2 (PjERLnf72W4UpTHX35j3qN) with NNN.mp4, NNN.jpg, queue.json; commit + push.
Stage set: keep the audience at z 8.5-12.5 and wide cameras high (y 11-12, z 19) or the audience blocks the stage. Props: dragon, fire, bubbles (animated); actors take show=[u0,u1]; SFX also fanfare, jaws, banjo, elevator, remix.

