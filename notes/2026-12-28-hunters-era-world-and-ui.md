# Hunters Era: world, trees, shading, UI (2026-12-28)

Cloud session. No game changes were made in it.

## Asked for
- Several different tree models, with branches in different places, used around the map.
- No basic Roblox grass textures.
- No curves in the terrain or the world. Do it like Calamity: if a slope is needed, make it from really small blocky stairs.
- Better shading.
- A more unique-feeling UI. Keep the hunter licenses as the save slots, and add a fourth.
- Later in the session: take notes on this session, and make every session take notes as it goes.

## Done
- Wrote the full request and a suggested plan into a session card. The owner started it, but it opened as a cloud session and stopped, because it had no Studio tools. A second card was withdrawn.
- Gave the owner a message to paste into a Local session they start themselves.
- Added `CLAUDE.md` with the note-taking rule, and this note.
- With the owner's OK, put both on the `main` branch so new cloud sessions pick up the rule.

## Decisions and findings
- The game is a Roblox Studio place on the owner's PC. This cloud session had no linked computer folder and no Roblox Studio tools, so it could not see or edit the game.
- The owner does not want files to insert by hand. They want it built directly in Studio.
- Roblox's smooth Terrain rounds things off, so the plan uses block parts for the ground and for the small steps.
- Fourth slot: the first menu script, written in an earlier chat, had a server check that only accepts slots 1 to 3. If the game still uses that check, slot 4 will not work until it is changed. Current scripts not seen.
- The Hive Notes vault answered `bad_key`: the key is not saved in the Default cloud environment, the only one that exists now.
- Session cards made from a cloud chat can open in the cloud even when asked to be local. Don't use them for Studio work. The owner has to start the session and pick Local.

## Not done or not tested
- Everything in the game itself: trees, ground, slopes, shading, UI, fourth slot.
- The Calamity reference images were mentioned but never arrived. The owner needs to paste them into the Local session.

## Next
1. Owner saves a copy of the place, opens it in Studio, starts a new Local session in the Hunters Era folder and pastes the message.
   That message also adds the note-taking rule to the PC's user-level `CLAUDE.md`, so every local session follows it.
2. That session looks at the current game first, backs up what it replaces, builds, playtests and shows before and after pictures.
