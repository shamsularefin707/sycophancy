# Psycofancy — Part One: The Academy

A Ren'Py mystery / academy / supernatural / detective visual novel by Md. Shamsul Arefin.
This repo holds the playable Part 1 (Prologue + Chapters 1–5, about 26,000 words, 53 choices, 3 bad endings and one way through).

## Download the playtest build

Every push to `main` builds the game on GitHub Actions and puts the files on the
**[playtest release](https://github.com/shamsularefin707/sycophancy/releases/tag/playtest)**:

| File | For | How to play |
| --- | --- | --- |
| `Psycofancy-Part1-Windows.zip` | Windows | Unzip the whole folder, then run `Psycofancy.exe`. If SmartScreen warns, choose *More info → Run anyway*. |
| `Psycofancy-Part1-Linux.deb` | Ubuntu, Mint, Debian | Double-click to install, or `sudo apt install ./Psycofancy-Part1-Linux.deb`. Start *Psycofancy* from the app menu, or run `psycofancy`. Remove with `sudo apt remove psycofancy`. |
| `Psycofancy-Part1-Linux.tar.bz2` | Any 64-bit Linux | Extract it and run `Psycofancy.sh`. No install needed. |
| `Psycofancy-Part1-Android.apk` | Android phones | Open the file on the phone and allow "install unknown apps" for your browser or file manager. |

Builds are also kept for 30 days under each run on the **Actions** tab.

## What's in the playtest

- The full Part 1 script, every branch, variable and ending from the script doc.
- A notebook (clues are added as you find them), a history log, save/load, rollback, skip, auto-forward.
- Location and day cards, a content-warning screen, an endings gallery and an end-of-Part-1 summary of every choice and meter.
- **The Prologue is finished:** real backgrounds, sprites, music and sound, staged as a cinematic
  (letterbox, film grain, slow camera moves, blur, blood FX and the glitch shader in the nightmare).
  Versioned releases (tags like `v0.2.0`) are listed on the [Releases](https://github.com/shamsularefin707/sycophancy/releases) page.
- **Placeholder art and sound in Chapters 1–5.** Backgrounds are labelled colour fields and CGs are title cards.
  Music and sound effects show as small "Music: …" / "Sound: …" captions; turn them off in Preferences → Playtest.

## Adding your art and music

- Backgrounds: save `game/images/bg/<name>.png` (or `.jpg`/`.webp`), 1280×720, using the names in
  `game/images.rpy` (for example `forest_road_night.png`). It replaces the placeholder automatically.
- CGs: the same, in `game/images/cg/` (`chimera_penelope.png`).
- Music and SFX: the cues are calls to `cue_music("…")` and `cue_sfx("…")` in the chapter files. Once you
  have audio files, map cue text to files in `game/engine.rpy` and play them there.

## How the code is laid out

```
game/
  script.rpy          start label, content warning, Part 1 ending
  prologue.rpy        hand-built cinematic Prologue (the converter skips it)
  cinematic.rpy       Prologue art, audio channels, camera moves, letterbox, VFX
  glitch_shader.rpy   GRIMUMU's glitch & RGB-split shader (nightmare)
  chapter1-5.rpy      generated from the script doc (don't edit by hand)
  variables.rpy       generated: every meter, affinity and flag
  images.rpy          generated: placeholder images for every [BG]/[CG] tag
  characters.rpy      characters and name colours
  engine.rpy          notebook, cards, cues, endings, placeholder art
  screens.rpy         the whole UI (no generated GUI images needed)
  options.rpy         name, version, build settings
  images/prologue/    Prologue backgrounds, sprites and FX
  audio/              Prologue music and sound effects
source/               the script, exported from the Docs script as markdown
tools/convert.py      script → Ren'Py converter
tools/patches.py      small fixes applied to the script before converting
tools/prologue_shots.rpy  plays the Prologue alone and saves screenshots (CI uploads them to the ci-logs release)
android.json          Android package settings
```

To regenerate the chapters after editing the script:

```bash
python3 tools/convert.py source game
```

The converter understands the script's format: `### N.M · Place · Time` scenes, `[BG:]`/`[CG:]`/`[MUSIC:]`/
`[SFX:]`/`[Notebook:]` tags, `**Name:** (direction) line` dialogue, italic thoughts, `**CHOICE**` /
`**DEDUCTION**` menus with `→ var +N, flag = value` effects, `**INVESTIGATE**` / `**FREE-TIME CHOICE**`
pick-three loops, and `If …:` / `Otherwise:` / `All paths continue:` branches.

## Building locally

Open the folder in the Ren'Py 8.6 launcher and use *Build Distributions* (Windows, Linux) or *Android*.
The CI workflow is `.github/workflows/build.yml`.

### Keeping the Android signature stable

Without a saved key, CI signs each APK with a fresh key, so a newer APK will only install after the old one
is uninstalled. To keep one key: generate `android.keystore` once
(`keytool -genkey -keystore android.keystore -alias android -keyalg RSA -keysize 2048 -keypass android -storepass android -validity 20000`),
then add its base64 (`base64 -w0 android.keystore`) as a repository secret named `ANDROID_KEYSTORE_B64`
(Settings → Secrets and variables → Actions). Never commit the keystore.

## Credits

Story, world and characters © Md. Shamsul Arefin. Fonts: Cinzel and Spectral (SIL Open Font License, in `game/fonts`).
Engine: [Ren'Py](https://www.renpy.org/).
Prologue music: Skye Ash (SKYETUNES 2015); the nightmare plays a slowed, detuned version of the same track.
"Bloodsplatter FX Pack" © 2020 Mia Rosado (BlueRoseSonata), [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/) — https://bluerosesonata.itch.io/free-blood-splatter-cgsfx
Dynamic Glitch & RGB Split Shader by [GRIMUMU](https://grimumu.itch.io/).
"Calamity" by Alisha Penny (Creative Commons Collection 2015) plays when Tristan wakes in the Prologue.
Title-screen music "Piano Instrumental 6" by AlkaKrab is not in this repository: its licence does not allow redistribution in open-source projects. Builds without it play the forest road theme on the title screen.
Fonts added for the dialogue, names and notebook: Crimson Text, IM Fell English SC, Kalam (SIL Open Font License).
