# Sycophancy — Part One: The Academy

A Ren'Py mystery / academy / supernatural / detective visual novel by Md. Shamsul Arefin.
This repo holds the playable Part 1 (Prologue + Chapters 1–5, about 26,000 words, 53 choices, 3 bad endings and one way through).

## Download the playtest build

Every push to `main` builds the game on GitHub Actions and puts the files on the
**[playtest release](https://github.com/shamsularefin707/sycophancy/releases/tag/playtest)**:

| File | For | How to play |
| --- | --- | --- |
| `Sycophancy-Part1-Windows.zip` | Windows | Unzip the whole folder, then run `Sycophancy.exe`. If SmartScreen warns, choose *More info → Run anyway*. |
| `Sycophancy-Part1-Linux.deb` | Ubuntu, Mint, Debian | Double-click to install, or `sudo apt install ./Sycophancy-Part1-Linux.deb`. Start *Sycophancy* from the app menu, or run `sycophancy`. Remove with `sudo apt remove sycophancy`. |
| `Sycophancy-Part1-Linux.tar.bz2` | Any 64-bit Linux | Extract it and run `Sycophancy.sh`. No install needed. |
| `Sycophancy-Part1-Android.apk` | Android phones | Open the file on the phone and allow "install unknown apps" for your browser or file manager. |

Builds are also kept for 30 days under each run on the **Actions** tab.

## What's in the playtest

- The full Part 1 script, every branch, variable and ending from the script doc.
- A notebook (clues are added as you find them), a history log, save/load, rollback, skip, auto-forward.
- Location and day cards, a content-warning screen, an endings gallery and an end-of-Part-1 summary of every choice and meter.
- **Placeholder art and sound.** Backgrounds are labelled colour fields and CGs are title cards.
  Music and sound effects show as small "Music: …" / "Sound: …" captions; turn them off in Preferences → Playtest.

## Adding your art and music

- Backgrounds: save `game/images/bg/<name>.png` (or `.jpg`/`.webp`), 1280×720, using the names in
  `game/images.rpy` (for example `forest_road_night.png`). It replaces the placeholder automatically.
- CGs: the same, in `game/images/cg/` (`penelope_nightmare.png`, `chimera_penelope.png`).
- Music and SFX: the cues are calls to `cue_music("…")` and `cue_sfx("…")` in the chapter files. Once you
  have audio files, map cue text to files in `game/engine.rpy` and play them there.

## How the code is laid out

```
game/
  script.rpy          start label, content warning, Part 1 ending
  prologue.rpy        ┐
  chapter1-5.rpy      ┘ generated from the script doc (don't edit by hand)
  variables.rpy       generated: every meter, affinity and flag
  images.rpy          generated: placeholder images for every [BG]/[CG] tag
  characters.rpy      characters and name colours
  engine.rpy          notebook, cards, cues, endings, placeholder art
  screens.rpy         the whole UI (no generated GUI images needed)
  options.rpy         name, version, build settings
source/               the script, exported from the Docs script as markdown
tools/convert.py      script → Ren'Py converter
tools/patches.py      small fixes applied to the script before converting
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
