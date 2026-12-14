# HIGH TIDE  /  Master prompt

[Home](../README.md) · [Follow-up prompts](iterations.md) · [Shot list](../docs/direction.md)

![The ship channel before the leap](../docs/anchor.jpg)

This is the production brief in a reusable form. It combines the original concept with the decisions that survived the final cut. Use it to start a new project with a coding agent, or open this repository and pick one [follow-up](iterations.md) to work on a single scene.

## Copy this into a new session

```text
Create HIGH TIDE, a 99-second animated adventure seen from just behind a
porcelain koi. The audience should feel they could turn left at the next
junction. Stage one continuous playthrough with scripted input, a responsive
camera and a legible objective. Start with the koi already in the air.

Make a white and vermilion fish with overlapping scales, cobalt patches,
gold whiskers, expressive eyes and flexible fins. It should read against
blue water even when the camera is high above the city. Carry its colours
through the coins, shop signs and mission rewards.

Build the route in three acts.

0–26.4 seconds. Leap out of a mosaic fountain. Swing through flower markets
towards a canal. Introduce Pico, a crab who offers a sun charm for ten shell
coins. Accept the job. Pass a sailor duck and a seal at a ferry pier. Launch
over the falls towards the beacon, roll to one side and dive.

26.4–52.25 seconds. Show a submerged city from above before descending under
a gilded arch. Let the coin trail choose one of two streets. Count ten
pickups. Approach a sleeping octopus and sing three notes. It opens a shell
and offers a pearl. Send a pulse through a mechanical iris. Spiral through.

52.25–99 seconds. Slip past a manta. Burst into daylight and climb beside
the beacon. Frame the whale from below as it covers the sun. Exchange the
pearl for sunlight. Carry a wave of gold across the sky. Reveal a course of
windmills, balloons and three gates. Ascend the falls, pass the same duck,
return the coins to Pico and wake the fountain. End on a mission summary.
Let the cursor hover over Next mission. Cut before the click.

Design the city in layers. Draw a distinct skyline, readable streets, then
the objects a player could touch. Use shutters, patterned awnings, masonry
trim, railings, lemon trees, mooring posts, pots, coral and little fish.
Keep the path readable. Use soft shadows and bright reflected light.

Build an offline renderer in Python with OpenGL and GLSL. Generate geometry,
motion, surfaces, HUD graphics, effects and a stereo score locally. Evaluate
the scene from absolute time. Produce independent three-second render jobs
on a single 60 fps timeline. Keep source, generated media and tests separate.

Start with a still and one playable three-second video preview. Check the
hero silhouette, scale, camera clearance and text at phone size. Then build
the remaining acts. Include commands to render stills, replace a take,
rebuild the music and finish a 3840 × 2160 master and a 1080p viewing copy.

Keep control prompts short. Show a result for each action. Preserve the
pier and its residents in world space even when their markers fade. Keep
music moving through the underwater lock, the last gate and the fountain.
Verify that all 5,940 frames and the 48 kHz score finish at 99 seconds.
```

## First checkpoint

Ask for a contact sheet at 0.18, 11.6, 27.5, 40.8, 52.25, 60.8, 67.5, 82.4 and 98.2 seconds. At thumbnail size, point to the fish, the next destination and the reason to go there. If any one of the three is hard to find, adjust framing before adding more objects.

[Continue to the twelve follow-ups →](iterations.md)
