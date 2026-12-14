## Entry point. The story itself lives in prologue.rpy (hand-built) and
## chapter1-5.rpy, which are generated from the script doc by tools/convert.py.
##
## Every launch: art notice -> content warning.
## First launch: straight into the Prologue, which ends on the title screen.
## After that: the title screen. "Begin" starts at Chapter 1, carrying the
## Prologue's choices forward.

default persistent.prologue_seen = False
default persistent.prologue_state = None
## Test harnesses (tools/) set this to jump straight to a label.
define _test_start = None

init python:
    menu_track = "audio/bgm/menu_music.ogg" if renpy.loadable("audio/bgm/menu_music.ogg") else "audio/bgm/forest_road.ogg"

label splashscreen:
    if _test_start:
        jump expression _test_start
    scene black
    $ renpy.pause(0.6, hard=True)
    call screen art_notice
    scene black with Dissolve(0.8)
    call screen content_warning
    scene black with Dissolve(0.8)
    return

## Shown instead of the title screen when the game opens.
label main_menu:
    if not persistent.prologue_seen:
        return          # first launch: starts the game at label start
    play music menu_track if_changed fadein 2.0
    call screen main_menu
    jump main_menu      # a sub-menu's Return lands here; show the title screen again

label start:
    stop music fadeout 1.5
    scene black
    window hide
    if persistent.prologue_seen and persistent.prologue_state:
        call restore_prologue
        jump chapter1
    jump prologue

## The Prologue's choices, kept so "Begin" can start at Chapter 1.
init python:
    PROLOGUE_VARS = ("c_prologue_1", "c_prologue_2", "courage", "fear", "selfishness", "rud")

    def save_prologue_state():
        st = {k: getattr(store, k) for k in PROLOGUE_VARS}
        st["notebook"] = [dict(e) if isinstance(e, dict) else e for e in store.notebook]
        persistent.prologue_state = st
        renpy.save_persistent()

label restore_prologue:
    python:
        for k, v in persistent.prologue_state.items():
            if k == "notebook":
                store.notebook = list(v)
            else:
                setattr(store, k, v)
    return

## End of the Prologue.
label prologue_done:
    $ save_prologue_state()
    if not persistent.prologue_seen:
        $ persistent.prologue_seen = True
        $ renpy.save_persistent()
        scene black with Dissolve(1.0)
        $ MainMenu(confirm=False)()
    jump chapter1

label part1_end:
    window hide
    scene black with Fade(1.0, 0.5, 1.0)
    call screen part_summary
    return
