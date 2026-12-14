# HIGH TIDE  /  Twelve follow-up prompts

[Home](../README.md) · [Master prompt](README.md) · [Production notes](../docs/production.md)

Use one prompt at a time. Times refer to the finished movie. The file links show where each decision lives in this implementation.

## 01 · The harbour at street level

> Keep the canal route and the koi. Give each block a purpose. Put shops and striped awnings near the water, shutters and balconies one storey up, and gardens on the roofs. Repeat a few architectural rules while varying frontage, height and setbacks. Leave a clear view of the beacon. Show me the same street from water level and from the jump.

[Districts](../src/districts.py) · [Facade details](../src/details.py) · [Frame](../docs/harbour.jpg)

## 02 · A fish that can carry a close-up

> Open on the eye and the gold rim of the koi. Keep the face in frame from the first sample. Move a wave down the spine, let the tail inherit more motion than the head, and let both fins bend. Throw two crowns of water, one at launch and one at landing. Check the silhouette at 0, 0.35, 1.15 and 2.4 seconds.

[Geometry](../src/forms.py) · [Deformation](../src/scene.vert) · [Camera](../src/voyage.py)

## 03 · Give the return a reason

> Introduce a crab at a shop on the way out. Let the camera slow down, look towards him and hold the offer long enough to read. Show a ten-coin price and a sun charm. When the same shop returns on the way home, change the action to Give coins. Keep the reward visible after the trade.

[Pico](../src/pico.py) · [Journal](../src/journal.glsl) · [Return frame](../docs/delivery.jpg)

## 04 · A harbour that remembers

> Keep the sailor duck, seal and pier in the harbour on both passes. Anchor each pin to a point on the actual object. Project it through the current camera and fade the pin separately. Review 17.45, 22.7, 24.9, 25.25, 77 and 82.4 seconds. At the last gate the duck should face the approaching koi.

[Harbour](../src/harbour.py) · [Projection](../src/interface.py) · [Homecoming](../docs/home.jpg)

## 05 · A second city under the first

> Reveal the city from above for about a second and a half. Show the crown of the arch, the streets beyond it and a tiny red fish for scale. Drop into pursuit as the koi goes through. Use windows and coral to separate the houses from the water. Keep clear space around the lane the player chooses.

[Atlantis](../src/atlantis.py) · [Reef](../src/reef.py) · [Route](../src/lagoon.py)

## 06 · Make a pickup feel earned

> Design one shell emblem and repeat it on the mission offer, the sculpted coins and the counter. Let the trail curve into the east channel. Give each coin a readable face, a rim flash and a pitched sound. Show exactly ten changes to the counter and one invitation to return to Pico.

[Coins](../src/mint.py) · [Lane timings](../src/lock.py) · [Score](../src/score.py)

## 07 · Teach one ability

> Stage the octopus encounter as a call and response. Slow down before its face. Sing three rising notes, pause, then let the keeper answer. Hinge the clam open, pass a single pearl to the koi and demonstrate Pulse on the next door. Let the wave arrive before the twelve leaves retract.

[Keeper](../src/keeper.py) · [Lock](../src/lock.py) · [Reward](../docs/gift.jpg)

## 08 · Cross the water twice

> Give the dive a crown of bubbles and the return a rotating current. Carry the motion across the exact scene changes at 26.40 and 52.25. Leave a textured shape on screen through the swap. Check the manta's moving wings and tail against the koi after the portal. Show a side view if their silhouettes merge.

[Compositor](../src/grade.frag) · [Manta check](../src/clearance.py)

## 09 · Let the whale take the light

> Wait until the camera clears the beacon before dropping underneath the koi. Let the whale cross the sun, then bring the pearl into the space between them. Sweep warm light over the water overhead and through the clouds. Keep the fish and the whale's eye readable at the exchange.

[Water](../src/water.frag) · [Whale](../src/tides.py) · [Light](../docs/light.jpg)

## 10 · A course in the clouds

> Pull back to show the balloon fleet, windmills and first gate together. Return to the chase before contact. Ease to quarter speed at the jump, breach and three gates, then catch up without moving the beat. Keep the camera impulse short. Check the full rotor sweep and the nearest balloon, including the camera path.

[Time warp](../src/voyage.py) · [Skyport](../src/skyport.py) · [Gate effects](../src/returning.py)

## 11 · Make the interface belong to the bay

> Match the interface to the water. Use rounded glass buttons, pearl highlights and shell icons. Keep the action verbs simple. Drop the opening menu. Save the soft background blur for the final results screen. Leave the koi swimming beside the panel while the cursor reveals Moon Bay.

[Icons](../src/nacre.py) · [Ornaments](../src/ornament.py) · [Mission screen](../docs/mission.jpg)

## 12 · Finish with a continuous score

> Listen from 46 to 52.3 seconds, through the final gate at 83 seconds, and across the fountain at 91.65. Keep the music and drums present under those effects. Preserve the two earlier gate pauses and the final chord. Rebuild the score, mux it with the existing picture and compare the video packets before and after.

[Mix](../src/score.py) · [Levels](../tools/levels.py) · [Assembly](../src/finish.py)
