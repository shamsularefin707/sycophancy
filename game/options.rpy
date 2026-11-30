## Sycophancy — project options.

define config.name = _("Sycophancy")
define gui.show_name = True
define config.version = "0.1.0"

define gui.about = _p("""
Sycophancy — Part One: The Academy.

Story and art direction by Md. Shamsul Arefin.
This is a playtest build: the backgrounds, CGs and music are placeholders.

Fonts: Cinzel and Spectral, under the SIL Open Font License.
""")

define build.name = "Sycophancy"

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
