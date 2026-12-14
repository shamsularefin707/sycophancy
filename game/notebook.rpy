## Tristan's notebook. Hand-written.
##
## note(text) in the story -> a "Save to notebook" prompt -> the closed
## notebook flies in, opens over the scene, and the entry is written onto its
## page with the scene it came from. The Notebook button (quick menu, game
## menu, title screen) opens the same book to browse, two entries per spread.

define NB_FONT = "fonts/Kalam-Regular.ttf"
define NB_INK = "#2b1d16"
define NB_INK_DIM = "#6b5444"
define NB_ZOOM = 0.72              # the page art is 1221x900
define NB_PER_SPREAD = 2

## Where the story is, for "noted in ..." lines.
default current_chapter = ""
default current_place = ""
## Tests set this so notes are filed without stopping for the prompt.
define notebook_auto = False
## Every clue ever found, across playthroughs (the title-screen notebook).
default persistent.journal = [ ]

image notebook_closed = "images/notebook/notebook.png"
image notebook_open = "images/notebook/notebook_page.png"

init python:
    def nb_entry(e):
        """Entries are dicts {text, scene}; old saves stored bare strings."""
        if isinstance(e, dict):
            return e.get("text", ""), e.get("scene", "")
        return e, ""

    def nb_scene():
        parts = [p for p in (store.current_chapter, store.current_place) if p]
        return " · ".join(parts)

    def note(text):
        if any(nb_entry(e)[0] == text for e in notebook):
            return
        entry = {"text": text, "scene": nb_scene()}
        if not notebook_auto:
            renpy.call_screen("note_prompt")
        notebook.append(entry)
        if not any(nb_entry(e)[0] == text for e in persistent.journal):
            persistent.journal.append(dict(entry))
            renpy.save_persistent()
        if not notebook_auto:
            renpy.call_screen("notebook_write", index=len(notebook) - 1)

    def nb_pages(entries):
        return max(1, (len(entries) + NB_PER_SPREAD - 1) // NB_PER_SPREAD)

## ---------------------------------------------------------------- the prompt

screen note_prompt():
    modal True
    zorder 150
    ## dim the scene a little so the prompt reads
    add Solid("#00000055") at nb_fade
    vbox:
        xalign 0.5 yalign 0.4
        spacing 10
        at nb_prompt_in
        add "notebook_closed" zoom 0.34 xalign 0.5 at nb_bob
        text _("Something worth remembering.") font "fonts/CrimsonText-Italic.ttf" size 26 color "#d9cbb5" xalign 0.5 outlines [(2, "#000000aa", 0, 0)]
        textbutton _("Save to notebook"):
            xalign 0.5
            action Return(True)
            style "nb_save_button"
            text_style "nb_save_button_text"
    key "K_RETURN" action Return(True)
    key "K_KP_ENTER" action Return(True)

style nb_save_button:
    background Frame(Solid("#2a1a12ee"), 0, 0)
    hover_background Frame(Solid("#4a2e1cf2"), 0, 0)
    padding (26, 10, 26, 12)
style nb_save_button_text:
    font "fonts/Cinzel.ttf"
    size 24
    color "#e9d6a8"
    hover_color "#fff1c9"

transform nb_fade:
    on show:
        alpha 0.0
        linear 0.3 alpha 1.0
    on hide:
        linear 0.3 alpha 0.0

transform nb_prompt_in:
    on show:
        alpha 0.0 yoffset 30
        easein 0.4 alpha 1.0 yoffset 0

transform nb_bob:
    subpixel True
    block:
        ease 1.4 yoffset -6 rotate -2
        ease 1.4 yoffset 0 rotate 0
        repeat

## ---------------------------------------------------------------- writing

## The closed notebook flies in and is replaced by the open book.
transform nb_closed_fly:
    subpixel True
    xalign 0.5 yalign 0.5 zoom 0.25 alpha 0.0 rotate -8
    easein 0.35 zoom 0.5 alpha 1.0 rotate 0
    pause 0.15
    linear 0.2 alpha 0.0 zoom 0.55

transform nb_book_open:
    subpixel True
    xalign 0.5 yalign 0.5 zoom NB_ZOOM * 0.9 alpha 0.0
    pause 0.45
    easein 0.35 zoom NB_ZOOM alpha 1.0

transform nb_book:
    xalign 0.5 yalign 0.5 zoom NB_ZOOM

screen notebook_write(index):
    modal True
    zorder 150
    default writing = False
    default done = False
    $ spread = index // NB_PER_SPREAD
    add Solid("#000000aa") at nb_fade
    add "notebook_closed" at nb_closed_fly
    fixed:
        at nb_book_open
        xysize (1221, 900)
        use nb_spread(notebook, spread, writing_index=(index if writing else -1), hide_index=(index if not writing else -1))
    timer 0.85 action SetScreenVariable("writing", True)
    timer 3.2 action SetScreenVariable("done", True)
    if done:
        text _("Click to close") font "fonts/CrimsonText-Italic.ttf" size 20 color "#cbbba5" xalign 0.5 yalign 0.985 at nb_fade
    key "dismiss" action If(done, Return(True), SetScreenVariable("done", True))

## One open spread, drawn in the book's own 1221x900 coordinates.
screen nb_spread(entries, spread, writing_index=-1, hide_index=-1):
    add "notebook_open"
    for side in range(NB_PER_SPREAD):
        $ i = spread * NB_PER_SPREAD + side
        $ x0 = 78 if side == 0 else 668
        if i < len(entries) and i != hide_index:
            $ etext, escene = nb_entry(entries[i])
            vbox:
                xpos x0 ypos 92 xsize 470 spacing 16
                text ("No. %d" % (i + 1)) font NB_FONT size 30 color NB_INK_DIM
                if i == writing_index:
                    text etext font NB_FONT size 40 color NB_INK line_spacing 2 slow_cps 38
                else:
                    text etext font NB_FONT size 40 color NB_INK line_spacing 2
            if escene:
                text (_("noted in: ") + escene) font NB_FONT size 24 color NB_INK_DIM xpos x0 ypos 770 xsize 470
        $ pg = spread * NB_PER_SPREAD + side + 1
        text str(pg) font NB_FONT size 26 color NB_INK_DIM xpos (x0 + 225) ypos 815

## ---------------------------------------------------------------- browsing

screen notebook():
    tag menu
    modal True
    default spread = max(0, nb_pages(nb_source()) - 1)
    $ entries = nb_source()
    $ last = nb_pages(entries) - 1
    add Solid("#07050af0")
    if main_menu:
        add "menu_bg" alpha 0.35
    fixed:
        at nb_book
        xysize (1221, 900)
        use nb_spread(entries, spread)
        if not entries:
            text _("Nothing written down yet.") font NB_FONT size 34 color NB_INK_DIM xpos 78 ypos 120
    text (_("Tristan's notebook") if not main_menu else _("Every clue found so far")) font "fonts/Cinzel.ttf" size 26 color "#c9a24a" xalign 0.5 ypos 14
    if spread > 0:
        textbutton "‹" action SetScreenVariable("spread", spread - 1) style "nb_turn" text_style "nb_turn_text" xalign 0.03 yalign 0.5
    if spread < last:
        textbutton "›" action SetScreenVariable("spread", spread + 1) style "nb_turn" text_style "nb_turn_text" xalign 0.97 yalign 0.5
    textbutton _("Close") action Return() style "nb_turn" text_style "nb_close_text" xalign 0.97 yalign 0.975
    key "K_LEFT" action SetScreenVariable("spread", max(0, spread - 1))
    key "K_RIGHT" action SetScreenVariable("spread", min(last, spread + 1))
    key "mousedown_4" action SetScreenVariable("spread", max(0, spread - 1))
    key "mousedown_5" action SetScreenVariable("spread", min(last, spread + 1))

init python:
    def nb_source():
        return persistent.journal if main_menu else notebook

style nb_turn:
    padding (12, 4)
style nb_turn_text:
    font "fonts/Cinzel.ttf"
    size 72
    color "#a08a6e"
    hover_color "#f2d98a"
style nb_close_text:
    font "fonts/Cinzel.ttf"
    size 26
    color "#a08a6e"
    hover_color "#f2d98a"
