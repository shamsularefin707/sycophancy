## UI screenshots for checking the look without playing.
## Copy into game/, run with SYC_SCREENS=<folder>, then delete it again.
## CI does this in the "UI screenshots" step.

init 999 python:
    import os
    SYC_SCREENS = os.environ.get("SYC_SCREENS")
    if SYC_SCREENS:
        _test_start = "syc_screens"

init python:
    def syc_log(msg):
        with open(os.path.join(SYC_SCREENS or "/tmp", "log.txt"), "a") as f:
            f.write(msg + "\n")

## Sits above modal screens, so its timer still fires.
screen syc_timer(wait):
    zorder 10000
    timer wait action Return()

label syc_shot(name, wait=0.8):
    $ syc_log("pause " + name)
    call screen syc_timer(wait)
    $ syc_log("shot " + name)
    $ renpy.screenshot(os.path.join(SYC_SCREENS, name + ".png"))
    $ syc_log("done " + name)
    return

label syc_screens:
    scene black
    show screen art_notice
    call syc_shot("01_art_notice", 1.6)
    hide screen art_notice
    show screen content_warning
    call syc_shot("02_content_warning", 1.6)
    hide screen content_warning

    ## Title screen, each face.
    show screen main_menu
    call syc_shot("03_menu_full", 1.0)
    python:
        for f in ("happy", "pout", "neutral", "smug"):
            renpy.get_screen("main_menu").scope["face"] = f
            renpy.call_screen("syc_timer", wait=0.6)
            renpy.screenshot(os.path.join(SYC_SCREENS, "04_menu_%s.png" % f))
    hide screen main_menu

    ## Textbox font with a long line.
    scene bg pro_forest_carriage at cam_drift
    show penny smiling at cine_pos(0.27, 0.56)
    $ pe("Thirty-one. Thirty-two. Brother, you skipped one. The crooked one had a face, and it was smiling at us the whole way past.", interact=False)
    call syc_shot("05_textbox", 1.0)

    ## Notebook: prompt, writing, browsing.
    $ current_chapter = "Prologue"
    $ current_place = "Gullielmo Manor, Tristan's bedroom"
    $ notebook[:] = [{"text": "The forest night. The monster struck me, ignored me, and took only Penelope.", "scene": "Prologue · Gullielmo Manor, Tristan's bedroom"}, {"text": "The cleaner carried a wardrobe alone that took three porters to bring up. \"Clean living.\"", "scene": "Chapter 2 · Hollustia Academy, the dormitory stairs"}, {"text": "The Professor of Diplomacy knew Penelope was taken from the carriage. The official record says fever.", "scene": "Chapter 2 · Lecture hall"}]
    scene bg pro_ceiling at ceiling_rest
    show screen note_prompt
    call syc_shot("06_note_prompt", 1.0)
    hide screen note_prompt
    show screen notebook_write(index=2)
    call syc_shot("07_notebook_opening", 0.5)
    call syc_shot("08_notebook_written", 3.6)
    hide screen notebook_write
    show screen notebook
    call syc_shot("09_notebook_browse", 0.8)
    hide screen notebook

    ## P.4 ceiling.
    scene bg pro_ceiling at ceiling_wake
    call syc_shot("10_ceiling_wake", 0.4)
    call syc_shot("11_ceiling_clear", 3.8)

    $ os._exit(0)
