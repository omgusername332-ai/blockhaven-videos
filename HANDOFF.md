# Blockhaven Shorts: handoff for a new chat

Read this first, then read the Hive Notes vault (the project's memory) before doing anything.

## Owner's standing rules
- Keep making Blockhaven story Shorts until tokens run out. Never stop to ask questions; pick sensible defaults.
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

## Engine v5 (owner request 2026-12-12): blocky R6-avatar look, fluid motion, lip sync, new voice
Owner shared 3 reference Roblox story videos and asked for: exact blocky-avatar style, walking with real arm/leg swing, fluid (not stiff) motion, no stutters or random pauses in the voice, only the talking character's mouth moving, no hair clipping, more expressions/animations, more detail. Story 046 was re-rendered in v5 as the review sample.
- Set `v=5` in Story(...) to get v5 voice/captions (`Story(..., voice='am_eric', speed=0.9, v=5)`). The character/world changes apply to every story the engine renders.
- Characters: R6 proportions (2x2x1 torso, 1x2x1 limbs, rounded 1.28 head), classic decal faces (same expression names), cloth textures (look `top`: tee|hoodie|jacket|knit|plaid|suit, `longSleeve`, `inner`, `tie`). Hair is built outside the head box and never covers the face; new hairTypes `swoop`, `curly`. Head pivots at the neck.
- Motion: every joint is blended frame to frame (smooth transitions, arm/head follow-through). Walk/run/sneak phase comes from distance travelled (feet plant, swing fades in/out with speed) and actors with `to` face their direction of travel, then turn back to `ry` (or `ryEnd`) when they stop. `toAt=[f0,f1]` = when the move happens (fractions of the scene). New anims: listen, shrug, clap, armscross, nod, headshake, jump, lookaround, kneel. Ponytails/scarf ends swing.
- Mouths: ONLY the speaker's mouth moves, driven by the voice loudness (scene `env`, 30 fps, written by tts.py). Speaker = scene `speaker` (actor id/char/index), or `speakAt=[[f0,f1,who],...]` (fractions of the line), else the first actor with anim talk. Other 'talk' actors switch to 'listen'. Narration with no speaker = no moving mouths.
- Voice (tts.py, v5): full-precision Kokoro `model.onnx` (the quantized model caused the stutter), voice am_eric (closest to the reference narrator), pauses inside a line shortened to 0.09 s / 0.16 s, 0.12 s gap between scenes (scene `gap` overrides), per-word timings in scene `words`.
- Captions (finish.py, v5): white lowercase 1-3 word chunks at y=560, emphasised words lime, timed to the real speech.
- Look: blue sky + light fog, neutral daylight, grass/wood/wallpaper textures, rooms have a ceiling and extend toward the camera.

## Real Roblox assets (owner request 2026-12-12: "use actual roblox models")
- Assets are NOT committed (public repo); re-run fetch.py with the ids below in a new session.
- `pipeline/rbx/fetch.py <assetId>...` downloads catalog items from assetdelivery.roblox.com (hosts allowed in the environment: assetdelivery.roblox.com, fts.rbxcdn.com, catalog.roblox.com, c0-c7.rbxcdn.com) and converts them into `pipeline/rbx/assets/` (hair/hat accessories -> mesh JSON + texture + attachment CFrame; classic Shirt/Pants -> 585x559 template PNG; face Decal -> PNG). `rbx/rbxm.py` reads binary .rbxm, XML .rbxmx and .mesh v1-v5.
- ONLY download FREE items (price 0, preferably creator "Roblox"). A download that included paid items was blocked as unauthorized access. Find items with the catalog search API, e.g. `catalog.roblox.com/v1/search/items/details?Category=3&CreatorName=Roblox&MaxPrice=0&Limit=30`.
- Actor look keys: `acc: [hairId, ...]` (replaces procedural hair), `rShirt: id`, `rPants: id` (real templates mapped onto the R6 parts). The head is the classic cylinder head; the 'smile' expression uses the real Smile decal (144075659); other expressions are drawn in the same classic style, and the talking mouth is drawn over the real eyes.
- Downloaded so far (free): hairs 1772336109 (red beanie + brown hair), 451221329 (blue), 376526888 (long blonde), 376548738 (brown charmer), 2956239660 (long red); shirts 398635081 plaid, 607785314 ROBLOX jacket, 144076358 motorcycle, 398633584 denim jacket + hoodie, 382538059 green jersey, 3670737444 simple pattern, 398634295 starburst + gray jacket; pants 398633812, 398635338, 398634487, 144076760, 382538503, 382537950.
- New props: plantern (paper lantern, lit/litAt), watertower, grass (instanced tufts). New set: hill (field, rolling hills, water tower, bench, path, town lights at night).
- Owner direction: copy the reference videos' VISUALS and STORYTELLING STYLE (first-person hook, small town, night mood, mystery -> twist -> emotional payoff, small white captions, no HUD badges or title cards), but NEVER their stories. Story 047 (The Lantern That Never Glowed) is the first one in this style.

## Engine v6 (owner request 2026-12-16: "real Roblox models, the refs' voice, no stiff animation, stories with meaning")
- Motion: `rbx/anim.py` downloads Roblox's own default R6 Animate KeyframeSequences (idle, idle2, walk, jump, fall, climb, sit, wave, point, cheer, laugh, dance 1-3) and bakes them at 30 fps into `rbx/assets/anims.json` (engine-space quaternion + pivot per joint). `pose()` uses them as the base layer (idle/talk/listen/... = Roblox idle + small additive acting; walk/run/push = Roblox walk, phase from distance travelled). Joint blending is now critically damped springs on rotations AND pivot positions.
- Look: `pipeline/tex/` = CC0 Poly Haven photo textures (512px). New sets `town` (realistic residential street: sided 2-storey houses with porches at x=0,+-22,+-44,+-66, front wall z=-4, porch deck z -4..-0.6 top y=.8, sidewalk z 4..7.5, road z 8..20, row across the road; opts night, houseCol, lamps:false) and `home` (room: hall|living|garage|bedroom; back wall z=-D/2, opts night, lampOn, wall, wainscot, window, door). New props: gclock (time, setTo/setAt, run/runAt), sidetable, sofa, ctable, rbed, workbench, mower, radio, toolbox, wrench, rmug, flashlight. Actor hold {on:'body'} attaches to the root instead of the hand. `accTint` recolours a real hair texture (e.g. grey for grandparents). Clothing templates of any resolution are scaled to the 585x559 layout.
- Voice: speaker-embedding comparison showed all three refs use one commercial TTS narrator that no free Kokoro voice/blend matches (best cosine ~0.17). af_heart (pitch ~200 Hz vs refs ~190 Hz, Kokoro's best-quality voice) at speed 1.05 is the default for v6.
- Captions v6 (finish.py): refs look = small bold white lowercase words at y=330, thin outline + soft shadow, no colour, no pop.
- Vertical framing tip: horizontal view is narrow (fov 40 -> ~4.9 studs wide at 10 studs). Two-shots need ~12-13 studs; faces ~3.5-4.5. Story 048 uses helper F(target, dist, yaw, h) for cameras.
- Story 048 "Grandpa's Clock" is the v6 sample.

## Engine v7 (owner feedback 2026-12-16: "animation still choppy"; "more supernatural/fantasy, interesting start to finish")
- Set story `v=7`. Motion fixes (all gated on v>=7):
  - Inertialization replaces the joint low-pass: the Roblox animation plays at full strength; only a discontinuity (anim switch, idle/idle2 switch, loop wrap, speaker change, facing snap, or any joint jump >0.5 rad) leaves an offset that springs away in ~0.3 s.
  - Walks (`to` with walk/run/sneak/push) use a trapezoid speed profile (0.38 s accel/decel, constant speed between) instead of ease-in-out, stride 3.4 studs per half-cycle, swing amount follows real speed.
  - Facing turns smoothly into the travel direction and back to `ryEnd`/`ry` (0.34 s), no snapping.
  - Listeners turn head (and a bit of body) toward whoever is speaking; the speaker glances at the nearest listener. `look2: False` on an actor disables it.
  - Small weight-shift sway on idle/listen/talk/armscross/hold. No fov "punch" on cuts.
- New props: crayondoor (open / openAt / openTo / openDur / light / power), drawing (kind dog|cake|rainbow|door|monster|empty|family), fridge, crayons, crayon (col), scribble (boiling black-crayon monster: h, w, reach, crouch, shiver, float, s, shrinkAt/shrinkTo), nightlight, rainbow. Props can define `userData.tick(t,u)` for per-frame animation.
- New FX `gray` (colour drain): `{'type':'gray','s':.8}` or ramp `s0`->`s1` over `ramp` of the effect's duration.
- Owner story direction: supernatural/fantasy premises with an exciting first line and escalating danger throughout; keep meaning/depth but avoid purely emotional "attachment" twists. Story 049 "The Crayon Door" is the v7 sample (reviewer fixes applied: fear rule planted early, Mom in danger, payoff from the rule, puppy gag in most scenes).
- Anti-clipping (v7, owner: "many things clip into each other"): `resolveClips()` runs when a scene is built. Characters (radius 1.3 x scale, 1.4 sitting), dogs and the scribble monster get circular footprints; furniture from the set and solid props (table, sofa, bed, fridge, cake, ...) get boxes. Characters are pushed apart and out of furniture and kept inside the room walls; characters standing on something (y > 0.5, e.g. sitting in bed) skip furniture. Each camera is shifted by the displacement of the actor it was aimed at, so framing survives. Opt out per scene with `noResolve`, per actor/prop with `noPush`. `dbg.js` logs the resolved positions (`RES` lines).
- Less stiff acting (v7): the speaker's arms, head and torso move with the loudness of the voice (beat gestures, accent nods); listeners nod now and then; face expression adds body language (scared/worried = tremble + glances, joy/happy = bounce, sad/cry = head down).

## Engine v7, part 2 (owner 2026-12-17: "animations are all the same", "use the voice I give you", "superpowers sometimes")
- Per-character animation sets: actor `style` = 'classic' (Roblox R6 default anims), 'r15' (Roblox R15 default Animate set, retargeted to R6) or 'rthro' (free Rthro Animation Package, bundle 356, retargeted). `rbx/anim.py` bakes all of them plus free Roblox emotes (salute, applaud, tilt, shrug, hello, point2, stadium) into anims.json; emote names can be used directly as `anim`. Paid animation packs must NOT be used.
  - Retarget: each R6 limb is aimed at the R15 end effector (upper-arm twist kept); torso = LowerTorso x Waist, head = Neck.
- Personality layer: actor `persona` = confident | shy | hyper | old | tough | cool | bubbly | nervous adds posture, tempo and fidgets on top, so two characters with the same anim still move differently.
- Arm avoidance: an arm that would enter a neighbour's body is slerped back just enough (`noArmFix` on an actor disables it).
- Time freeze: scene `freezeAt` (u, 0-1) and optional `unfreezeAt`; everything stops except actors/props marked `unfrozen=True`. Story 050 helper FROZEN(at) = gray .5 + blue tint + ring.
- `check_cams.py <story>`: static per-shot report (actor off-axis angle, distance, face visibility; flags TOO_CLOSE / BLOCKS / BACK / CUT). Run it before dbg.js frames.
- Owner narration: `python3 narrate.py <story> <audio>` after a normal `tts.py` run. It aligns the owner's recording (e.g. made in CapCut/TikTok text-to-speech with the voice they want) to the Kokoro reference read with MFCC DTW, cuts it into per-scene clips at pauses, and stores out/<story>/narr.json; tts.py re-applies it as long as the narration text is unchanged. We do not clone the reference narrator's voice ourselves.
- Story 050 "Hold Your Breath" is the sample (superpower story; reviewer fixes applied: Rex's freeze is sandwich-powered, the twist is planted in scene 4, birthday = deep breath not blowing out).
