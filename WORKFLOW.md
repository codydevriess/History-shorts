# Making a History Oopsie short

Code lives on branch `videos`. Finished videos go to branch `media`, which holds only the newest batch and serves the public download links.

1. `bash setup.sh`
2. Pick two topics from `topics.md` that are not under Done, from different eras or places. Add new ideas when fewer than 10 remain. Avoid mass-casualty disasters, war crimes, living people and current politics.
3. Check every fact and number with at least two independent, reliable sources. Leave out what sources dispute, or say "about". Never present a legend as fact.
4. Write `episodes/<name>.py` (lowercase, underscores), modelled on `episodes/vasa_1628.py`.
   - 8 to 10 scenes, 45 to 65 seconds. Simple English, short sentences, one idea per scene.
   - The first line is the surprise, in under 3 seconds. Include one everyday comparison (like the cabinet on a skateboard). End with a twist or payoff.
   - Spell numbers and odd names phonetically in the spoken text: `('spoken','caption')`.
   - Draw NEW visuals that show what is being said; reuse helpers from `lib.py`, but do not recycle Vasa scenes. Something must move in every scene. Original drawings only: no logos, known characters or likenesses.
   - Keep important things between y=230 and y=1300 and x=60 to x=960. Captions sit at y=1440.
   - Deaths: calm tone, no joke, no sound effect, scene index in `QUIET`.
5. `python3 make.py <name> sheet`, look at `out/sheet.png`, fix overlaps, cut-off shapes and unclear drawings. Then `speech`, and fix words that come out wrong. Then `full`, and look at `out/check.png`.
6. Publish the files: `bash publish_media.sh <name1> <name2>` prints the public links.
7. After upload, move each topic to Done with date, episode name and YouTube id, commit the episode and topics.md, push to `videos`.
