## Psycofancy — project options.

define config.name = _("Psycofancy")
define gui.show_name = True
define config.version = "0.1.0"

define gui.about = _p("""
Psycofancy — Part One: The Academy.

Story and art direction by Md. Shamsul Arefin.
This is a playtest build: the Prologue has its final art and sound; the
chapters after it still use placeholder backgrounds, CGs and music.

Fonts: Cinzel, Spectral, Crimson Text, IM Fell English SC and Kalam, under the SIL Open Font License.
Prologue music: Skye Ash (SKYETUNES 2015); "Calamity" by Alisha Penny (Creative Commons Collection 2015).
Title music: "Piano Instrumental 6" by AlkaKrab.
Sound effects: heartbeat by Soundious, scream by PopcornVevo.
"Bloodsplatter FX Pack" © 2020 Mia Rosado (BlueRoseSonata), CC-BY 4.0.
Dynamic Glitch & RGB Split Shader by GRIMUMU.
""")

define build.name = "Psycofancy"

define config.has_sound = True
define config.has_music = True
define config.has_voice = False

define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = Fade(.5, .5, .5)

define config.window = "auto"
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)

default preferences.text_cps = 45
default preferences.afm_time = 15

define config.save_directory = "Sycophancy-arefin-1"
define config.window_icon = "gui/window_icon.png"

## Rollback is part of reading a detective story, so leave it on.
define config.rollback_enabled = True

init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('tools/**', None)
    build.classify('source/**', None)
    build.classify('README.md', None)
    build.classify('renconstruct.toml', None)
    build.classify('tools_assets.json', None)
    build.classify('**.keystore', None)
    build.documentation('*.html')
    build.documentation('*.txt')

    ## Android permissions: none are needed beyond the defaults.
    build.android_permissions = [ ]
