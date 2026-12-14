## Tristan's notebook. Hand-written.
##
## The player writes the notebook. The Note button on the textbox (or N)
## saves the line on screen. Clues are hidden in the script: clue(text) runs
## just before a clue's line and keeps it "live" for that line and the two
## after it. Noting during that window writes the clue itself (marked as a
## clue, counted in clues_found); otherwise the line is kept as a personal
## note. Only the very first clue asks: "Save to notebook" or "Nah, it's a
## hassle". The closed notebook flies in, opens over the scene, and the entry
## is written onto the page with the scene it came from. The Notebook button
## (quick menu, choice screens, game menu, title screen) opens the book to
## browse, two entries per spread.

define NB_FONT = "fonts/Kalam-Regular.ttf"
define NB_INK = "#2b1d16"
define NB_INK_DIM = "#6b5444"
define NB_ZOOM = 0.72              # the page art is 1221x900
define NB_PER_SPREAD = 2

## Where the story is, for "noted in ..." lines.
default current_chapter = ""
default current_place = ""
## Tests set this so the first-clue prompt never stops them.
define notebook_auto = False
## The clue live on screen right now, if any.
default active_clue = None
default clues_found = 0
default persistent.notebook_tutorial_done = False
define CLUE_WINDOW = 3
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

    def clue(text):
        """Called just before a clue's line. Live for that line and the next two."""
        store.active_clue = {"text": text, "scene": nb_scene(), "seen": 0, "taken": False}

    ## Older scripts and saves call note(); it means the same thing.
    note = clue

    def _clue_tick(event, interact=True, **kwargs):
        if event == "begin" and store.active_clue is not None:
            store.active_clue["seen"] += 1
            if store.active_clue["seen"] > CLUE_WINDOW:
                store.active_clue = None

    config.all_character_callbacks.append(_clue_tick)

    def _current_line():
        who = store._last_say_who
        what = renpy.filter_text_tags(store._last_say_what or "", allow=set())
        name = None
        if who:
            ch = getattr(store, who, None)
            name = getattr(ch, "name", None)
        if name:
            return "%s: \u201c%s\u201d" % (name, what)
        return what

    def _has(entries, text):
        return any(nb_entry(e)[0] == text for e in entries)

    def take_note():
        """The Note button."""
        c = store.active_clue
        if c is not None and not c["taken"] and not _has(notebook, c["text"]):
            entry = {"text": c["text"], "scene": c["scene"], "clue": True}
            c["taken"] = True
            store.clues_found += 1
            if not _has(persistent.journal, c["text"]):
                persistent.journal.append(dict(entry))
                renpy.save_persistent()
        else:
            text = _current_line()
            if not text or _has(notebook, text):
                renpy.notify(_("Already in your notebook."))
                return
            entry = {"text": text, "scene": nb_scene(), "clue": False}
        notebook.append(entry)
        renpy.show_screen("notebook_write", index=len(notebook) - 1)
        renpy.restart_interaction()

    def nb_tutorial_done():
        persistent.notebook_tutorial_done = True
        renpy.save_persistent()

    def nb_show_tutorial():
        return (store.active_clue is not None and not store.active_clue["taken"]
                and not persistent.notebook_tutorial_done and not notebook_auto)

    def nb_is_clue(e):
        return isinstance(e, dict) and e.get("clue", True)

    def nb_pages(entries):
        return max(1, (len(entries) + NB_PER_SPREAD - 1) // NB_PER_SPREAD)

## ---------------------------------------------------------------- first clue

## Shown inside the say screen on the first clue the player meets.
screen note_tutorial():
    zorder 150
    ## swallow clicks and keys so the line can't be skipped past the question
    button:
        xysize (1280, 720)
        background Solid("#00000066")
        action NullAction()
    key "dismiss" action NullAction()
    vbox:
        xalign 0.5 yalign 0.34
        spacing 12
        at nb_prompt_in
        add "notebook_closed" zoom 0.3 xalign 0.5 at nb_bob
        text _("This seems worth remembering.") font "fonts/CrimsonText-Italic.ttf" size 28 color "#e6d8c2" xalign 0.5 outlines [(2, "#000000aa", 0, 0)]
        hbox:
            xalign 0.5
            spacing 22
            textbutton _("Save to notebook"):
                action [Function(nb_tutorial_done), Function(take_note)]
                style "nb_save_button"
                text_style "nb_save_button_text"
            textbutton _("Nah, it's a hassle"):
                action Function(nb_tutorial_done)
                style "nb_skip_button"
                text_style "nb_skip_button_text"
        text _("From now on it's up to you: the Note button (or N) writes down any line you want to keep.") font "fonts/CrimsonText-Italic.ttf" size 21 color "#b8a9c2" xalign 0.5 text_align 0.5 xmaximum 760 outlines [(1, "#000000aa", 0, 0)]

style nb_save_button:
    background Frame(Solid("#2a1a12ee"), 0, 0)
    hover_background Frame(Solid("#4a2e1cf2"), 0, 0)
    padding (26, 10, 26, 12)
style nb_save_button_text:
    font "fonts/Cinzel.ttf"
    size 24
    color "#e9d6a8"
    hover_color "#fff1c9"
style nb_skip_button is nb_save_button:
    background Frame(Solid("#120c16dd"), 0, 0)
    hover_background Frame(Solid("#2a1d30ee"), 0, 0)
style nb_skip_button_text is nb_save_button_text:
    color "#a898b0"
    hover_color "#e9dcf0"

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
    button:
        xysize (1280, 720)
        action If(done, Hide("notebook_write"), SetScreenVariable("done", True))
    add "notebook_closed" at nb_closed_fly
    fixed:
        at nb_book_open
        xysize (1221, 900)
        use nb_spread(notebook, spread, writing_index=(index if writing else -1), hide_index=(index if not writing else -1))
    timer 0.85 action SetScreenVariable("writing", True)
    timer 3.2 action SetScreenVariable("done", True)
    if done:
        text _("Click to close") font "fonts/CrimsonText-Italic.ttf" size 20 color "#cbbba5" xalign 0.5 yalign 0.985 at nb_fade
    key "dismiss" action If(done, Hide("notebook_write"), SetScreenVariable("done", True))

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
                hbox:
                    spacing 18
                    text ("No. %d" % (i + 1)) font NB_FONT size 30 color NB_INK_DIM
                    if nb_is_clue(entries[i]):
                        text _("{font=DejaVuSans.ttf}\u2726{/font} clue") font NB_FONT size 28 color "#8a2f2a"
                    else:
                        text _("note") font NB_FONT size 28 color NB_INK_DIM
                if i == writing_index:
                    text etext font NB_FONT size 40 color NB_INK line_spacing 2 slow_cps 38
                else:
                    text etext font NB_FONT size 40 color NB_INK line_spacing 2
            if escene:
                text (_("noted in: ") + escene) font NB_FONT size 22 color NB_INK_DIM line_spacing -4 xpos x0 ypos 752 yanchor 1.0 xsize 450
        $ pg = spread * NB_PER_SPREAD + side + 1
        text str(pg) font NB_FONT size 24 color NB_INK_DIM xpos (x0 + 225) xanchor 0.5 ypos 760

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
    text (_("Tristan's notebook") if not main_menu else _("Every clue found so far")) font "fonts/Cinzel.ttf" size 26 color "#c9a24a" xalign 0.5 ypos 8
    $ nclues = clues_found if not main_menu else len([e for e in persistent.journal if nb_is_clue(e)])
    text (_("Clues found: %d of %d") % (nclues, CLUE_TOTAL)) font "fonts/CrimsonText-Italic.ttf" size 22 color "#a898b0" xalign 0.03 yalign 0.975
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
