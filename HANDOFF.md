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

## Owner style feedback (2026-12-10) — APPLY TO ALL NEW STORIES
Owner shared two viral references (millions of views): an epic "golden scarf scholars" story (great storytelling + animation) and a comedy "town where everyone is named Adrian" story. Owner: "stories should have good animation, attention to detail and good character development."
What made them work (from frame study):
- FIRST-PERSON narrator ("I"), a protagonist with a distinctive look that never changes, and a small named cast with distinct designs (rival/mentor, best friend, parent).
- Character arc: a flaw or habit is set up early (e.g. studying alone at night) and pays off in the climax; the rival shows his true colors; the ending changes how the world treats the hero.
- One strong premise with a RUNNING VISUAL GAG in almost every shot (name tags, labels, signs, doghouse with the name) and a twist ending that flips the premise.
- Characters DO things in every shot (carry, throw, build, hide, hug), not just stand and talk; reaction close-ups with big expressions; over-the-shoulder conversation shots.
- Mood lighting: warm candles/torches at night, glowing accessories, sparkles on magic moments; busy detailed sets with readable signs.
Engine v4 additions (2026-12-10), use them for detail/character identity:
- look: hairType 'messy'|'ponytail'|'bob' (plus spiky/buns/bald/short/bun/long); hat 'bucket'|'beanie'|'wizard'|'crown'|'police'|'top' (+hatColor, hatBand); robe:'#color' (long coat); scarf:'#color' + scarfGlow:0..1; tag:'NAME' (HELLO my name is sticker on chest).
- actor hold={'type':'book', ...prop opts, 'off':[x,y,z], 'rot':[..], 'hand':'left'} attaches a prop to the hand.
- anims: carry, think, hug, throw, dance, cry, hold, sneak (plus idle talk walk run wave shock scared cheer sad frozen sit sleep fly point facepalm laugh).
- props: candle (flickering point light), torch (flickering, big light), nametag (text=...).
- actor flags: flat=True (paper-thin, e.g. a shadow on a wall; use rx=-1.57 and y>=.2 to lay it on the sidewalk), noFace=True, keep=True (never auto-hidden as a camera blocker; npc and shadow chars are otherwise hidden when on the camera line).

## Review step (owner request 2026-12-11): before rendering any story, have a separate Claude agent review it
Spawn a general-purpose agent that reads the story_src file + out/NNN/preview_s.jpg and HANDOFF style notes, scores it and lists concrete fixes; apply fixes, re-preview, then render. Reviewer's rules:
1. If the narration names it, it must be visible in that frame (props, characters, the gag). Check previews for it.
2. Write the hero's flaw first and the exact climax line where it flips. Narrator is "I" with a fixed v4 look.
3. One running visual gag in ~80% of shots, as a visible object (name tags, clock, ghost behind the hero), not only a HUD number.
4. No black/white-out/back-of-head frames; dark scenes get a candle/torch; FX must not cover the face on the key beat; text props readable at phone size (<=3 lines, big).
5. First 3 seconds state the weird premise as a first-person fact; every shot gives someone an action verb (carry, hold, throw, sneak, hug).

## No z-fighting (owner request 2026-12-11)
Engine now uses logarithmicDepthBuffer and camera near .25 / far 400. When placing props, never put two surfaces in the same plane: decals/signs/tags/windows sit >= 0.03 in front of the surface they are on, stacked boxes must not share faces, a prop on a table needs y = table top + half its height (+0.01). Check close-ups in dbg frames for flicker/striping before rendering; the reviewer agent should flag it too.

## v5 style (owner request 2026-12-11, from 2 more viral refs: "insect war swordsman" + "town where everything ALMOST happens")
Owner: "stories should be detailed and have development, interesting, a good start to hook the viewer; smoother animation; more detail in the surroundings; voice should sound like the refs; pay attention to detail and meme references."
Story recipe (both refs follow it):
1. Line 1 = the world rule as fact: "In this town/world, ___." Then a RAPID montage (1-2 s per example) of the rule in action, each with a visible gag + sound.
2. "I'm NAME." + a quantified history of the flaw ("49 to 50", "minus ten thousand"), then a NAMED rival (Chad-type) who wins effortlessly.
3. Stakes with a number/deadline (DAY 1/7, one rule that must never be broken), a mentor/best-friend line that sets up the flip.
4. Escalating attempts (each fails with a sound gag), a low point, then the climax where the flaw flips into the win.
5. Twist + callback payoff (the rival gets the hero's old embarrassment), a short meme button line at the end.
- Meme-aware lines in the narrator's voice (e.g. "Bro got rizzed by a bug", "Then parry this", "Chad's face? Priceless", "aura", "NPC", "K."). Keep them short and on a beat; never explain the joke.
- Character voice lines: write `<<voice|line>>` inside scene text (e.g. `<<am_onyx|Nice weather.>>`, `<<af_kore|Bro.>>`, `<<am_puck|Thanks, Mom.>>`). tts.py voices them separately.
- Meme SFX: scene `sfx=[[t_seconds, name, vol]]`, names: boom (vine boom), bong, ding, pop, whoosh, slash, scratch (record scratch), sad (trombone), crunch, cheer, gasp. One every 1-2 scenes, on the punchline word.
Voice: narrator = Kokoro blend `am_echo*0.6+bm_fable*0.4`, speed 1.24 (~220 wpm; ref 235 wpm). Chosen by speaker-embedding similarity to the refs (am_michael scored lowest of the male voices). Set via Story(..., voice=..., speed=...).
Engine v5: pose crossfade between anims (smooth, 0.32 s; actor `blend` overrides), softer cut punch-in; outdoor backdrop on every outdoor set (snow-capped mountain range, pine hills, close pine ring, grass tufts, flowers; `backdrop:false` to disable); street has 13 houses with chimneys + picket fences + a second row; rooms are taller with ceiling, wallpaper/wainscot, curtains, ceiling lamp, window view, walls extended toward the camera (no more lavender void above walls); auto-shots favour medium/wide (close-up distance 6.6).
Aura-style floating label: actor `aura=-47000` (number or text like 'NPC'), `auraTo`, `auraAt=[u0,u1]` counts it; crowds take `auras=[...]`.
Framing rule: portrait 9:16 = narrow horizontal view (~4 units wide at 10 units). Keep foreground actors out of the camera line; check every shot with dbg.js (now writes to $SCR or out/_dbg; DW=360 for bigger frames).
Gotchas: crowds must be passed as `crowd=CR(...)` (a positional CR breaks the engine); FX `at` <= 1 is a FRACTION of the scene, > 1 is seconds (sfx times are always seconds).

## v5 loop workflow (2026-12-11, owner asleep: "keep making videos until tokens run out")
1. Write `pipeline/story_src/NNN.py` (v5 recipe above). Use the per-story `cam(..., k=1.3)` wrapper (pulls manual cameras back; portrait is narrow) and `scam` (k=1) for stage shots.
2. `python3 story_src/NNN.py && python3 tts.py NNN-slug && node preview.js NNN-slug`, look at out/NNN/preview_s.jpg, fix, then spawn the reviewer agent (rules in "Review step"), apply fixes, check key beats with `SCR=... node dbg.js NNN-slug t1,t2`.
3. Queue render: `./rq.sh NNN-slug` (waits for running renders). Chain after a specific one: `until grep -q RENDER_END out/PREV/render.log; do sleep 15; done; ./rq.sh NNN-slug`. Render ~3 fps at 720p (a 2-min Short ~20-25 min).
4. After RENDER_END: `python3 review.py NNN-slug` (look at review.jpg), then `python3 pub2.py NNN-slug` (720p copy + queue.json in scratchpad pub/, updates pipeline/page2.json), copy final.mp4 to repo root NNN.mp4, append to posting.json queue, publish_files to queue page 2 (PjERLnf72W4UpTHX35j3qN) with NNN.mp4, NNN.jpg, queue.json; commit + push.
Stage set: keep the audience at z 8.5-12.5 and wide cameras high (y 11-12, z 19) or the audience blocks the stage. Props: dragon, fire, bubbles (animated); actors take show=[u0,u1]; SFX also fanfare, jaws, banjo, elevator, remix.

## v6 style: blocky avatar look (owner request 2026-12-11, from a "Roblox-like characters" reference)
Owner: "change the style to be like this, kinda like roblox characters, then change the pfp and banner accordingly."
- Engine default is now `style:'avatar'` (story key `style`, or `?style=classic` URL param for the old chunky look). Characters: R6-like proportions (torso 2x2x1, limbs .98x2x1 touching, small sharp bevel), rounded-CYLINDER head with a simple decal face (small dark oval eyes, thin smile, light blush) wrapped on the front, plastic shading.
- Clothing is drawn as canvas textures, not extra boxes: shirt with collar/folds, hoodie (pocket + strings) when `hood`, stripes when `stripe`, belt + waistband, sleeves + skin hands on arms, shoes as the bottom of the legs. New look keys: `shirtStyle` tee|hoodie|stripes|dots|plaid|jacket, `jacket:'#c'`, `vest:'#c'` (safety vest), `tie:'#c'`, `print:'TEXT'` + `printColor` (chest print), `sleeveLen` 0..1.
- Hair/hats/goggles sit in a scaled head group (same hairType/hat options); `spiky` now has real cone spikes.
- World: blue daytime sky, grey brick pavers on the sidewalk, concrete/glass shop fronts. Captions: white Comic Neue Bold with a black outline (emphasis words yellow), font in pipeline/fonts (setup.sh installs it).
- Channel art: `node channel_art.js ../channel_art && python3 channel_art.py ../channel_art` renders channel_art/pfp.png (800x800) and banner.png (2560x1440) from stories/_pfp.json and _banner.json with the engine itself.

## v6.1 total revamp (owner request 2026-12-12, 3 Roblox story refs; "forget the old model style")
Roblox Studio can't run in the cloud container (needs Windows/Mac + login + GUI), so the three.js engine was rebuilt to the Roblox look:
- Characters: R6 blocky avatars, solid-colour clothes with a faint knit texture (long sleeves by default, `shortSleeves:true` for tees), sneakers with white soles, rounded-cylinder head with a TINY classic face (two small black ovals + thin smile), anime hair meshes (hairAV: spiky cones, messy strands with a fringe, long/bob/ponytail panels, buns). The face is a front decal: never frame a pure profile or the back of a head; turn actors 3/4 to camera (ry ~1.0 toward a camera on the right).
- World: new sets `lane` (row of 2-storey wood-siding townhouses, shingle roofs, framed windows, flower boxes, mailboxes, Victorian lamp posts `vlamp` with real light, slab sidewalk, asphalt or `cobble:true`, barrels) and `field` (9000 instanced grass blades, `path`, trees, distant houses, `tall`). Props `wtower` (water tower with town name, loudspeaker, `on` red glow, `h`), `swing`, `lantern` (light=True, power, range). Night fog is short: keep far props within ~40 units.
- Look: UnrealBloom post-processing for avatar style (`?post=0` to disable, `?bloom=` strength), camera handheld micro-drift and Roblox stiff-limb walk for story v>=6, no comedy reaction-pops for v>=6.
- Captions for v>=6: 2-3 word lowercase phrases at the TOP (Inter Display bold, white, thin black outline), emphasis words yellow (`caps:'word'` for the old style).
- Story recipe (from the refs, esp. the quiet horror ones): line 1 = a strange town rule as plain first-person fact; hyper-specific numbers and objects; one tiny creepy vignette; a named family member who carries the emotion; a small habit planted early (and a quiet moment that changes it) that flips in the LAST line so the whole story rereads; calm narration (speed ~1.08), short sentences, no meme jokes. First v6 story: 055 The Water Tower Counts Us.
