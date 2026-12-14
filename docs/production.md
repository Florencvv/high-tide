# Building a continuous chase

The movie contains 5,940 frames at 60 fps. A take is a three-second render job. Frame 180 belongs to the second job and follows frame 179 without a cut. Any take can be rendered independently.

[Voyage](../src/voyage.py) converts playback seconds into the scene timeline. The koi jumps above the fountain and slows to talk to Pico. From 14.72 seconds onward, use the remapped playback clock and subtract six seconds for scene time until the closing orbit starts to slow at 92.19. [The renderer](../src/render.py) uses the submerged set from 26.40 to 52.25 seconds of playback. It then subtracts another 24 seconds to rejoin the harbour route. A swirl of foam covers each change of coordinates. The score mirrors those offsets and adds dedicated cues for both splashes, the shop and the results screen.

## 1. Draw the route

Open [flight.py](../src/flight.py). Coordinates are in world units, with Z pointing up. Route rows contain time and the koi's position. Camera rows contain time, a three-component eye offset, a three-component target offset, vertical field of view and roll in degrees. Both offsets are relative to the koi. Move them independently to adjust how far the player can see into a turn.

The outbound route uses shape-preserving interpolation. Cubic splines guide the return. The fish faces a short chord through the curve. Banking and two full rolls use its local forward axis. Over the fountain a separate curve regulates screen rotation as the camera looks down. During the closing orbit a small lens shift holds the fish to the right as the mission panel unfolds on the left. The final pose holds on the next destination.

Underwater, [lagoon.py](../src/lagoon.py) supplies a second pair of curves with the same column format. The fish slows in front of the shell. Its gaze moves away from its direction of travel so it can watch the keeper. The arc ends with a complete roll into the aqueduct.

### Changing speed without losing sync

At 17.08, 54.13, 69.5, 76.5 and 83 seconds, the camera and fish ease down to quarter speed. For an offset d within a window of radius r, the scene clock subtracts 0.75 d (1 − (d/r)²)³. The correction vanishes at the centre, so each gate stays on its musical beat. Both ends of the window meet the original clock at full speed. The renderer evaluates each subframe at that adjusted instant.

In [grade.frag](../src/grade.frag), three layers of bubbles continue through the change of sets. At the second crossing they spiral around the centre of the frame. The camera dip at the whale starts after the lighthouse clears. To check clearances in the balloon sequence, run `python src/clearance.py --course`.

## 2. Make the world respond

[quest.py](../src/quest.py) contains the pickup times, gate times and key cues. A cue has a start, a simulated keypress time and an action index. [journal.glsl](../src/journal.glsl) draws the prompts over the graded picture. [returning.py](../src/returning.py) positions each gate at the route position at contact, aligns it to the path tangent and expands it for the chase camera.

Changing a time involves three places. Update the event in the quest file, match the burst times in [scene.vert](../src/scene.vert) and shift the associated sound in [score.py](../src/score.py). Check for the camera passing the ring after the koi. Small rings need to stay alive longer as they move towards the edges of the screen.

The submerged interaction has its own timing in [lagoon.py](../src/lagoon.py). [keeper.py](../src/keeper.py) sweeps a varying radius along eight cubic curves. Two rows of suckers follow the local frame on each curve. A shared vertex displacement moves the skin and suckers together. The shell opens around a hinge at its back. One pearl travels from its interior to the moving fish.

[lock.py](../src/lock.py) times the east-lane markers, the pulse, twelve independently transformed shutters and the path from the city back to the reef. The player sings at 39.02 seconds and uses the acquired pulse at 47.65 seconds. The lock reacts at 48.08. The delayed response allows the first ring to travel to the door.

### Turn a landmark into a mission

[Pico](../src/pico.py) sits on a jetty to the left of the first canal. Project the point above his hat into the camera view in [interface.py](../src/interface.py). As the camera gets closer, replace the hovering marker with a short invitation. Slow the fish, turn the lens towards the shop and hold the offer long enough to read. Change the marker to a check mark on the way home.

[Mint](../src/mint.py) builds both faces of the coin from concentric rings, relief, enamel and a pearl. Each pickup sends a miniature of that coin across the picture towards the counter. To move the sequence, keep the 0.515 second spacing in the scene, counter and musical cues in sync. The first coin is at 29.90 seconds and the tenth at 34.535.

### Attach an icon to a place

The gold cap of the blue striped post in [harbour.py](../src/harbour.py) supplies the anchor for the ferry icon. The marker uses the same camera projection as the geometry, including the camera roll. Place its lower tip directly on the cap by subtracting 35.5 layout units times the icon scale from its projected centre. Fade it out while the elevated stream obscures the pier. It returns on the same post when the camera swings around. If the route changes, review the occlusion times in [interface.py](../src/interface.py) again.

The duck and seal have separate transforms for their heads and waving limbs. They signal other places to explore while the koi follows its original route. Both landmarks remain in the harbour on the return trip. Only the projected icons fade with proximity.

### Keep the mascot sharp

The fish writes its silhouette to the alpha channel in [scene.frag](../src/scene.frag). Water carries that mask through refraction. When the menu is visible, [grade.frag](../src/grade.frag) blurs the surroundings and rejects taps that hit the mascot. The same 3D fish swims alongside the mission results.

[Nacre](../src/nacre.py) draws translucent glass, shells, checks and buttons. [Ornament](../src/ornament.py) draws the title, reward panel, pointer and Moon Bay postcard. The glyphs and illustrations share a 4096-pixel square texture. Screen positions use a 1920 × 1080 layout with the origin at top left. The shader interpolates button sizes, pointer paths and hover states on the playback clock.

## 3. Light the town

[render.py](../src/render.py) builds depth maps for fixed scenery from seven directions and renders a local shadow map around the fish. A reflected view gives the water a moving image of the town. The upper canal and lower harbour sit at different heights. The main pass draws opaque geometry first, then water using the previous colour and depth, then the grade and HUD. The master averages two offset samples per output frame.

The submerged set uses local shadows, caustics, depth-dependent colour absorption and a separate water background. [atlantis.py](../src/atlantis.py) makes the buildings and arches. [reef.py](../src/reef.py) adds coral, swaying plants, schools and drifting jellyfish.

The city and wildlife are generated locally. [forms.py](../src/forms.py) defines the reusable shapes. [skyport.py](../src/skyport.py) uses a dedicated random seed for the return course. Keep random choices out of the per-frame draw loop. Otherwise a blade of grass can change shape every time the scene is sampled.

## 4. Check the route

Run these commands from the project directory with the dependencies in [requirements.txt](../requirements.txt).

```powershell
python src/clearance.py --course
python src/swimcheck.py
python build.py stills --width 1920 --at 23 28 33.6 34.8 39.8 42.3 46.85 47 63.5 68 70.5 77.32 86.9 89.98
```

The first check samples the animated manta surface and tail against the koi centre at 301 times from 20 through 25 seconds. The closest sampled point is about 3.79 world units away at 22.85 seconds on the harbour clock, or 52.85 seconds in the movie. The course check uses approximate envelopes for towers, swept rotor disks and balloons. The second script samples static surfaces, deformed arms, shell and the centres of moving marine life on the city timeline. It reports close approaches for review. These numbers help identify shots for visual inspection. They do not measure screen overlap or certify every triangle.

## 5. Render and listen

```powershell
python build.py render
python build.py music
python build.py check
python build.py finish
```

The score, Little Current, uses synthesized tones, filtered noise and short room reflections. A rising interval accompanies the sparks and comes back at the gates. Short pauses in the music highlight the dive, breach and first two sky gates. Keep the score continuous through the underwater lock, the last gate and the fountain. The final gate leads straight into a quieter return to the shop. At 48 kHz each frame spans 800 stereo samples.

The render stage writes H.264 takes using NVENC. The check stage decodes every frame, verifies presentation times and brightness, and creates the smaller viewing copy with Lanczos downsampling. The finish stage joins each set of video packets without another video encode, adds AAC audio and verifies frame count, timestamps and duration. If a render stops, rerun the same command. After editing a shot use `--redo` with its take numbers. Rebuild all takes when changing shared materials or lighting.

[Gallery](gallery.md) · [Creative brief](direction.md) · [Project](../README.md)
