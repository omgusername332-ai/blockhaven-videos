# Hunters Era: character animation rebuild (2026-12-29)

Cloud session. **The game was not opened or changed.** This note holds the study of the reference clips and the plan for the Local session that does the work.

## Asked for
"Completely improve the character animation system." Get as close as possible to the reference videos. Main complaints about the current game:
1. Torso looks locked while arms and legs move.
2. Arms and legs get pulled too far apart.
3. Robotic, stiff, goofy.
4. No natural body movement or follow-through.
5. Body parts don't feel connected.

Rules from the owner:
- Inspect the rig, animation scripts, movement controller and Studio objects **before** changing anything, and explain the cause first.
- Keep the existing rig, gameplay and controls. No two systems driving the same joints.
- Don't fix it by locking the torso, stretching joints or spreading limbs.
- Rebuild the logic if the system underneath is the problem. "Prioritize body mechanics over exaggerated animation."
- Test afterwards and fix what is left.
- Look at or replace the notes in Hive Notes.

## Done
- Went through both clips frame by frame and wrote the motion guide below.
- Nothing in Studio. No computer folder was linked to this session.

## Decisions and findings
- **Both clips are the reference game** (the HUD reads "Calamity ver.1347"). The clip of Hunters Era itself did not arrive, so its problems are known only from the owner's description.
- The reference character is **R6**: one solid block per arm and leg, no elbows or knees. The quality comes from the torso, timing and holds, not from extra joints. If Hunters Era is R6, elbows and knees can't bend without changing the rig, and the reference doesn't need it.
- Hive Notes answered `bad_key` again, so nothing there was read or replaced.

## Motion guide from the clips
Times are read from frames 0.07 s apart. Angles are estimates by eye: use them as starting values and tune against the clip.

| Move | Timing | What the body does |
|---|---|---|
| Walk (~15 studs/s) | full cycle ~0.93 s | Torso upright, small twist against the legs. Arms stay near the body with a small swing. Head level. |
| Sprint (~30 studs/s) | full cycle ~0.56 s | Whole torso leans forward ~25-30 degrees and stays there. Chest twists ~20-25 degrees each way. Forward arm comes up and **across the chest**, not out to the side; the other goes back behind the body. Opposite arm and leg. Lifted leg is pulled up under the body. Head counters the twist and faces forward. |
| Walk to sprint | ~0.2 s | Lean and arm swing grow together. No pop. |
| Sprint to stop | ~0.2 s | Torso comes upright from the lean, legs settle into a staggered stance, one foot slightly forward. |
| Idle | slow | Body turned slightly off centre, feet staggered, arms hanging a little away from the body. Very small breathing. Never perfectly symmetrical. |
| Jump | rise ~0.3 s | Arms come up in front on the way up, open out to the sides at the top, stay raised while falling. Legs nearly together, one slightly ahead. |
| Landing | ~0.2-0.3 s | Arms drop from raised to hanging, small settle, then idle. No large squash. |
| Attack wind-up | ~0.35-0.45 s on the first swing, ~0.2-0.25 s inside the combo | **Torso turns first**, well away from the target (~60-70 degrees), and leans. The arm follows the torso. Legs take a wide step. |
| Attack strike | ~0.13 s | Torso whips through to the other side. Arm is carried by it. Fastest part of the move. |
| Attack hold | ~0.2-0.3 s | Pose is held at the far end with a slow drift. That hold sells the weight. |
| Combo | one swing about every 0.55-0.75 s | The end pose of one swing is the wind-up of the next. It never returns to idle between swings. |

What makes it look good, in order of importance:
1. The torso leads and limbs follow. In attacks the chest does most of the turning.
2. Feet stay planted while the chest twists and leans.
3. Slow, fast, hold timing instead of even speed.
4. Arms cross in front of the body and stay attached at the shoulder.
5. The head looks forward while the body turns under it.

## Likely causes in Hunters Era (guesses: check each against the real scripts)
- **Scripts writing `Motor6D.C0` every frame while animations also play.** The Animator writes `Transform`, and the final joint is `C0 * Transform * C1:Inverse()`. The two add up, which gives limbs pulled apart and jitter.
- The default `Animate` script still running next to a custom one.
- `C0:Lerp(...)` with a fixed amount per frame: speed depends on frame rate, looks robotic.
- Limb poses that contain position offsets, or offsets added onto the current value so they grow.
- Nothing ever drives `RootJoint`, so the torso is locked. On R6 the legs hang from the torso, so turning it also swings the legs. People often stop animating it for that reason. The fix is to counter the hips, below.
- R6 joint frames are rotated 90 degrees, so angles typed as if they were normal axes spread the limb sideways.

## Build plan for R6 (if the rig is R15, same ideas, using Waist/Root/Hip joints)
1. One controller owns the joints. Never edit `C0` or `C1` at runtime; restore them to rest values if something has.
2. Real animation tracks (idle, walk, run, jump, fall, land, attacks) go through the Animator with fade times ~0.15-0.2 s. Playback speed follows the real ground speed so feet don't slide. Idle < Movement < Action priorities.
3. One small extra layer on top for turn lean, start/stop lean and landing settle. Multiply it onto `Motor6D.Transform` in `RunService.PreSimulation`, after the Animator has written that frame. Rebuild from the Animator's value each frame, never from last frame's own result. If no track wrote the joint this frame, start from identity.
4. Use springs driven by delta time. Starting limits: turn lean 8 degrees, start/stop lean 6 degrees, landing dip 0.25 studs.
5. Turn a rotation `R`, written in torso axes, into the joint's own axes:
   `Transform = C0.Rotation:Inverse() * R * C0.Rotation`
   This is rotation only, so the shoulder or hip can't separate.
6. Keep the feet planted when the torso turns by `Rt` (in root part axes):
   - hip rotation `R = Rt:Inverse() * L`, where `L` is the leg rotation wanted in root part axes
   - lean around the hips, not the middle of the torso: move the torso by `p - Rt * p` with `p = Vector3.new(0, -1, 0)` at normal R6 size
   - neck gets part of `Rt:Inverse()` so the head stays forward
7. Limb position offsets: zero by default, and never more than ~0.15 studs.
8. `Transform` does not replicate. Tracks played on the player's own character do, but the extra layer has to run on every client for every nearby character.
9. Turn the extra layer down to 0 while attacks, stuns or ragdoll play, so it doesn't fight them.

## Test list
Idle 10 s; walk, sprint and stop; strafe and 180 degree turns; jump, fall and land; full attack combo standing and moving; equip and unequip; respawn; two players in a test server; 30 and 60 fps. For each: feet not sliding, limbs attached, torso moving, no jitter, attack hit timing unchanged.

## Not done or not tested
- Rig type, scripts and movement controller of Hunters Era: not seen.
- No animation was built. The build plan has not been run in Studio.
- Hive Notes not read, not updated.

## Next
Owner saves a copy of the place, opens it in Studio with the Roblox Studio MCP server on, starts a **Local** session on the PC and pastes the message from the chat, with the clip of Hunters Era attached. That session inspects first, explains the cause, then builds and tests.
