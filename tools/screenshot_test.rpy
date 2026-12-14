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

    ## Notebook: first-clue question, writing, browsing.
    $ current_chapter = "Chapter 2"
    $ current_place = "Hollustia Academy, the library, then the librarian's desk"
    $ notebook[:] = [{"text": "The forest night. The monster struck me, ignored me, and took only Penelope.", "scene": "Prologue · Gullielmo Manor, Tristan's bedroom", "clue": True}, {"text": "Helios: \u201cYoungest princes in my family are always sickly. It's practically tradition.\u201d", "scene": "Chapter 2 · Hollustia Academy, the dining hall", "clue": False}]
    scene bg pro_ceiling at ceiling_rest
    $ clue("Safrene is sixteen and has never been ill. Her mother paid guards who never left her alone. \"They will not take this one.\" The guards were dismissed at the academy gate.")
    $ persistent.notebook_tutorial_done = False
    $ th("She has never been ill. Not once. Her mother paid for that, and the academy gate undid it.", interact=False)
    call syc_shot("06_first_clue_question", 1.0)
    $ nb_tutorial_done()
    $ take_note()
    call syc_shot("07_notebook_opening", 0.5)
    call syc_shot("08_notebook_written", 3.6)
    hide screen notebook_write
    show screen notebook
    call syc_shot("09_notebook_browse", 0.8)
    hide screen notebook
    $ th("She has never been ill. Not once. Her mother paid for that, and the academy gate undid it.", interact=False)
    call syc_shot("09b_note_button", 0.6)

    ## P.4 ceiling.
    scene bg pro_ceiling at ceiling_wake
    call syc_shot("10_ceiling_wake", 0.4)
    call syc_shot("11_ceiling_clear", 3.8)

    $ os._exit(0)
