<p align="center">
  <img src="docs/title.svg" alt="HIGH TIDE · Cinema Final" width="100%">
</p>

<p align="center">
  <strong>One koi. Two cities. A race to bring the tide home.</strong><br>
  99 seconds &nbsp;·&nbsp; 4K at 60 fps &nbsp;·&nbsp; Python + OpenGL + GLSL &nbsp;·&nbsp; Original stereo score
</p>

<p align="center">
  <a href="#first-render">First render</a> &nbsp; / &nbsp;
  <a href="prompts/README.md">Master prompt</a> &nbsp; / &nbsp;
  <a href="prompts/iterations.md">Follow-ups</a> &nbsp; / &nbsp;
  <a href="docs/making-of.md">Making of</a> &nbsp; / &nbsp;
  <a href="docs/gallery.md">Gallery</a>
</p>

<p align="center">
  <img src="docs/voyage.gif" width="720" alt="Five glimpses of the journey, from the koi's first leap to the windmills above the bay">
</p>

**HIGH TIDE** is a game-style animated short built with Codex. The camera follows a porcelain koi out of a fountain, through a flooded city and back over the rooftops. The shop, pickups, button presses and cursor follow a scripted playthrough. There is no live input.

The buildings, fish scales, animated fins, water, interface and music all come from code. The gallery and preview are outputs. You can render the film without any of the pictures in this README.

| [The harbour](docs/harbour.jpg) | [The keeper](docs/keeper.jpg) | [The wind corridor](docs/windmills.jpg) |
|:---:|:---:|:---:|
| ![The beacon beyond the harbour](docs/harbour.jpg) | ![The octopus wakes inside a clam](docs/keeper.jpg) | ![Koi heading for a gate between windmills](docs/windmills.jpg) |
| **00:18** · Clear the falls | **00:40** · Sing for the pearl | **01:08** · Chase the light |

## First render

Use **64-bit Windows**, Python 3.14 and an NVIDIA GPU with a desktop OpenGL 4.5 driver. Video export needs H.264 NVENC. The reference build used an RTX 4060 Ti with 8 GB of VRAM. Keep around 16 GB free for a full build. The interface reads fonts from the Windows Fonts directory.

Open PowerShell in the cloned repository. A local virtual environment keeps the four pinned packages together.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build.py stills --width 1920 --at 0.18 27.5 63.18 82.4
```

Open `out/t27.5.jpg`. You should see the koi above the roofs, facing a large arch. The stills command writes review JPEGs up to 1,152 pixels wide. All generated files stay in `out/`.

**Try three seconds of motion.** Take 9 runs from 27 to 30 seconds. This command renders and checks 180 frames, then writes a silent viewing copy.

```powershell
.\.venv\Scripts\python.exe build.py preview --width 1920 --samples 1 --takes 9
```

Play `out/master-1920-1/view-09.mp4`. To try the whale, use `--takes 20`. For the last gate, use `--takes 27`.

## Build Cinema Final

Start the full 4K render with two samples per frame.

```powershell
.\.venv\Scripts\python.exe build.py all
```

For a faster full-length draft, use `build.py all --width 1920 --samples 1` with the same Python executable. You can also run each stage separately.

| Command after `python` | Result |
|---|---|
| `build.py render` | 33 independent takes, numbered 00 through 32 |
| `build.py music` | `out/Little Current.wav`, 48 kHz stereo |
| `build.py check` | Decode every frame, check timing and create 1080p takes |
| `build.py finish` | Join the takes, mux AAC audio and verify the timeline |
| `tools/levels.py` | Measure the WAV at the ten main sound cues |

The default build creates these files under `out/`.

- `HIGH-TIDE-CINEMA-FINAL-3840x2160-60.mp4` — full master
- `HIGH-TIDE-CINEMA-FINAL-1080p60.mp4` — full viewing copy
- `HIGH-TIDE-CINEMA-FINAL-preview-1080p60.mp4` — 12-second harbour excerpt

### Change a shot

The film has one timeline. Take boundaries are checkpoints for rendering. To find the relevant take, divide the time in seconds by three and round down. At **63.18 seconds**, the whale lights the sky in take **21**.

1. Open [water.frag](src/water.frag) and find `float gift`. Adjust the warm light on the ocean overhead.
2. Run the stills command with `--at 62.7 63.18 63.85 64.23` to compare the approach and release.
3. Render a new preview with `--takes 21 --redo`. The renderer reuses complete takes unless you request a rebuild.
4. For the full film, rebuild every affected take at matching settings. The light spans takes 20 and 21. A shared shader edit can affect the entire route.

```powershell
.\.venv\Scripts\python.exe build.py render --takes 20 21 --redo
.\.venv\Scripts\python.exe build.py check --takes 20 21
.\.venv\Scripts\python.exe build.py finish
```

The last command needs **all 33** master and viewing takes plus the WAV. For a music-only edit, run `music` and `finish` with the completed render still on disk.

![A wave of sunlight crosses the sky as the whale passes overhead](docs/light.jpg)

## How we made it

The first cut ended at the whale. Giving the koi a reason to return changed the whole film. Pico offers a job in the first canal, the coins mark a route below the city and the final climb brings the same pier back into view. [Read the production story](docs/making-of.md) or go straight to the [shot list](docs/direction.md).

| Area | Start here |
|---|---|
| Route, camera and quarter-speed beats | [flight.py](src/flight.py) · [voyage.py](src/voyage.py) · [lagoon.py](src/lagoon.py) |
| Geometry, terraces and foliage | [forms.py](src/forms.py) · [town.py](src/town.py) · [districts.py](src/districts.py) · [details.py](src/details.py) |
| Harbour residents and side mission | [pico.py](src/pico.py) · [harbour.py](src/harbour.py) · [mint.py](src/mint.py) |
| Submerged streets, wildlife and the lock | [atlantis.py](src/atlantis.py) · [reef.py](src/reef.py) · [keeper.py](src/keeper.py) · [lock.py](src/lock.py) |
| Manta, whale, air fleet and homecoming | [tides.py](src/tides.py) · [skyport.py](src/skyport.py) · [returning.py](src/returning.py) |
| Objectives, icons and animated menus | [quest.py](src/quest.py) · [interface.py](src/interface.py) · [nacre.py](src/nacre.py) · [ornament.py](src/ornament.py) · [journal.glsl](src/journal.glsl) |
| Lighting, water and compositing | [render.py](src/render.py) · [scene.vert](src/scene.vert) · [scene.frag](src/scene.frag) · [water.frag](src/water.frag) · [grade.frag](src/grade.frag) |
| Sound, encoding and review | [score.py](src/score.py) · [film.py](src/film.py) · [check.py](src/check.py) · [finish.py](src/finish.py) |

## Check a finished movie

```powershell
.\.venv\Scripts\python.exe tools/verify.py out/HIGH-TIDE-CINEMA-FINAL-1080p60.mp4
.\.venv\Scripts\python.exe src/clearance.py --course
.\.venv\Scripts\python.exe src/swimcheck.py
```

The first command decodes the complete film. Add `--compare previous.mp4` to compare encoded video packets with a previous mix of the same resolution. The other two commands report sampled distances in the harbour and submerged city. See the [limits of these checks](docs/production.md#4-check-the-route).

## Troubleshooting

- **No OpenGL context** — [gl.py](src/gl.py) uses Windows WGL. Run from a desktop session with the GPU driver active. macOS and Linux would need a different context layer.
- **Missing encoder** — run `python -c "import av; print('h264_nvenc' in av.codecs_available)"` in the environment. The encoder also needs compatible NVIDIA hardware and drivers. Stills and music can be tested independently.
- **Missing fonts** — check the filenames in [interface.py](src/interface.py) against the fonts installed with Windows. Font files are not bundled.
- **An old shot keeps appearing** — use `--redo` and keep `--width` and `--samples` consistent across the render, check and finish stages.

[Technical notes](docs/production.md) · [All 32 frames](docs/gallery.md) · [Prompt sequence](prompts/README.md)
