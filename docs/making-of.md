# How HIGH TIDE grew from 33 to 99 seconds

[Home](../README.md) · [Master prompt](../prompts/README.md) · [Technical notes](production.md) · [Gallery](gallery.md)

![A koi above the harbour](harbour.jpg)

The first version had a good question. What happens if a fish clears the lip of a fountain and keeps going? It took five more cuts to give it a satisfying answer.

| Cut | Length | What we learned |
|---|---:|---|
| High Tide | 33 s | A close-up of the koi could hold a shot. The city needed landmarks that worked from two heights. |
| Sunreturn | 66 s | The whale could send us back. Gates gave the flight a rhythm and a destination. |
| Pearlbound | 90 s | The submerged city needed its own encounter. Singing to the keeper earns the power that opens the exit. |
| Gilded Current | 99 s | A ten-coin job connects the first canal to the last. We prototyped a pause menu and a mission summary. |
| Current | 99 s | We spent the opening seconds on a leap. We kept the menu at the end and fixed disappearing harbour residents. |
| Cinema Final | 99 s | Wider views, an eclipse, five speed changes and a final sound pass gave the route its sense of scale. |

## Draw the city twice

At water level a striped awning tells you where to stop. After the jump it almost disappears. Now the blue domes and the lighthouse have to tell you where you are. We built those two readings into the same set. [Districts](../src/districts.py) establish the silhouette, [town](../src/town.py) places the blocks and [details](../src/details.py) supplies the close-up rhythm of windows and rails.

| The first offer | The same shop on return |
|---|---|
| ![Pico offers a charm](pico.jpg) | ![Delivering coins](delivery.jpg) |

The most useful test was a return journey. A pier that was switched off after its first appearance left a bare shoreline when the camera looked back. The fix was to keep the pier and residents in world space. A pin can fade as the player passes it. The dock has to stay. Compare [the dive](quay.jpg) with [the return](home.jpg).

## Give a choice a visible consequence

The kiosk shows a shell. Ten coins carry that shell along one branch of a street. A player can follow the route with the text covered. The counter, sound and flash confirm each pickup. The crab's reward gives the last stretch a purpose.

| Choose a street | Make a sound | Spend the new ability |
|---|---|---|
| ![Two underwater lanes](fork.jpg) | ![The keeper hears the koi](keeper.jpg) | ![The iris starts to open](iris.jpg) |

The pearl makes the next lesson short. The player has just learned Pulse. A circular door waits straight ahead. A ring travels out from the fish, reaches the face of the door and opens it. Changing that order by a few frames makes the lock feel automatic.

## Put the camera in the story

The city reveal, the whale and the windmills each break the chase distance. Look at the relative size of the koi in the three frames below. We move the camera within the scene so the near and far layers shift at different rates.

| 27 s · Above the streets | 61 s · Below the whale | 67 s · Above the fleet |
|---|---|---|
| ![Arch and rooftops](city.jpg) | ![The whale covers the sun](eclipse.jpg) | ![A course opens up](fleet.jpg) |

Our first low camera passed through the beacon. Delaying the descent until the tower clears keeps the shot continuous. In [voyage.py](../src/voyage.py), `lenses` changes the framing and `retime` changes the instant that the scene samples. The latter slows the world to 25% at contact, then catches up before the next cue. Neither change requires cutting a frame out of the timeline.

## Build the sound around the route

[Little Current](../src/score.py) is generated in stereo from tones, envelopes, filtered noise and short reflections. We gave the keeper a lower-pitched answer to the koi's rising call. A small pickup interval grows into a gate chord. At the final gate the music keeps moving under the hit.

The last revision changed audio alone. We listened across the lock at 46–52 seconds, the third gate at 83 seconds and the fountain at 91.65 seconds. Removing four short dips preserved momentum. The first two sky gates still take a breath. Reusing the encoded pictures let us compare two mixes against identical frames.

![The restored fountain](sun.jpg)

## Work in three-second pieces

Frame 1,644 is 27.4 seconds into the film. Integer division by 180 puts it in take 9, at local frame 24. A take always evaluates the global clock, so that frame has the same camera pose whether you render the entire route or just the arch.

Use this loop when changing a scene.

1. Choose one question, such as whether the coin trail is visible before the fork.
2. Render a still before, during and after the action.
3. Render the relevant take with `preview --redo` and watch the transition at normal speed.
4. Check the neighbouring takes, especially when changing a spline or a shared shader.
5. Rebuild the affected master takes and run `check` and `finish`.

[Build commands](../README.md#first-render) · [Twelve scene prompts](../prompts/iterations.md)
