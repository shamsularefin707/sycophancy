## Story engine: notebook, cards, placeholder art and sound cues.
## The chapter files call these; see tools/convert.py for how script tags map here.

default notebook = [ ]
default current_day = ""
default persistent.endings = set()
default persistent.show_cues = True

define ENDING_NAMES = [
    ("Framed", "Ending 4 · Chapter 4"),
    ("Silenced", "Ending 3 · Chapter 5"),
    ("Brother", "Dread ending · Chapter 5"),
]

init python:
    import re as _re

    def _pretty(name):
        return name.replace("_", " ").title()

    def _bg_colors(name):
        n = name.lower()
        if n == "black":
            return ("#000000", "#000000")
        if "forest" in n:
            return ("#0b1410", "#1d2a22")
        if "night" in n or "cavern" in n or "facility" in n or "stair" in n or "archive" in n:
            return ("#0a0b16", "#1b1830")
        if "dusk" in n or "evening" in n:
            return ("#1c1020", "#3a2232")
        if "dawn" in n:
            return ("#1a1824", "#3b3346")
        return ("#1a1a22", "#34303c")

    def placeholder_bg(name):
        for ext in ("png", "jpg", "jpeg", "webp"):
            f = "images/bg/{}.{}".format(name, ext)
            if renpy.loadable(f):
                return f
        top, bottom = _bg_colors(name)
        label = "" if name == "black" else _pretty(name)
        return Fixed(
            Solid(bottom),
            Transform(Solid(top), ysize=430),
            Text(label, font="fonts/Cinzel.ttf", size=26, color="#ffffff22", xalign=0.97, yalign=0.66),
            xysize=(1280, 720))

    def placeholder_cg(name):
        for ext in ("png", "jpg", "jpeg", "webp"):
            f = "images/cg/{}.{}".format(name, ext)
            if renpy.loadable(f):
                return f
        return Fixed(
            Solid("#050307"),
            Text("[[ CG: " + _pretty(name) + " ]", font="fonts/Cinzel.ttf", size=34, color="#8a6f86", xalign=0.5, yalign=0.42),
            xysize=(1280, 720))

    def note(text):
        if text not in notebook:
            notebook.append(text)
        renpy.notify(_("Notebook updated"))

    def show_day(text):
        store.current_day = text
        renpy.show_screen("day_card", text=text)

    def location_card(place, time):
        renpy.show_screen("location_card", place=place, time=time)

    def cue_music(text):
        if persistent.show_cues:
            renpy.show_screen("cue", kind="music", text=text)

    def cue_sfx(text):
        if persistent.show_cues:
            renpy.show_screen("cue", kind="sfx", text=text)

    def unlock_ending(name):
        persistent.endings.add(name)
        renpy.save_persistent()

    def deduction_banner():
        renpy.show_screen("deduction_banner")

## Transforms used by the generated script.
transform desaturate:
    matrixcolor SaturationMatrix(0.0) * BrightnessMatrix(-0.05)

define redflash = Fade(0.05, 0.0, 0.4, color="#7a0000")

image vignette = Fixed(
    Transform(Solid("#000"), alpha=0.35),
    xysize=(1280, 720))

## Cards --------------------------------------------------------------------

screen location_card(place, time):
    zorder 50
    timer 3.2 action Hide("location_card")
    frame:
        style "card_frame"
        xalign 0.0 yalign 0.06
        at card_slide
        vbox:
            text place style "card_place"
            if time:
                text time style "card_time"

screen day_card(text):
    zorder 51
    timer 3.2 action Hide("day_card")
    frame:
        style "card_frame"
        xalign 1.0 yalign 0.06
        at card_fade
        text text style "card_day"

screen cue(kind, text):
    zorder 49
    timer 3.0 action Hide("cue")
    text ("Music: " if kind == "music" else "Sound: ") + text:
        style "cue_text"
        at card_fade

screen deduction_banner():
    zorder 60
    timer 1.6 action Hide("deduction_banner")
    text _("DEDUCTION") style "banner_text" at card_fade

transform card_slide:
    on show:
        alpha 0.0 xoffset -40
        easein 0.5 alpha 1.0 xoffset 0
    on hide:
        easeout 0.6 alpha 0.0

transform card_fade:
    on show:
        alpha 0.0
        linear 0.4 alpha 1.0
    on hide:
        linear 0.6 alpha 0.0

screen big_card(title, subtitle=""):
    modal True
    zorder 100
    add Solid("#000")
    vbox:
        align (0.5, 0.5)
        spacing 18
        at card_fade
        text title style "big_title"
        if subtitle:
            text subtitle style "big_subtitle"
    key "dismiss" action Return()
    timer 6.0 action Return()

label chapter_card(title):
    $ parts = title.split(":", 1)
    window hide
    scene black with fade
    call screen big_card(parts[0].strip(), parts[1].strip() if len(parts) > 1 else "")
    return

label title_card(title):
    window hide
    call screen big_card(title)
    return

label ending_card(title):
    window hide
    scene black with Fade(1.0, 0.5, 0.5)
    call screen big_card(title, _("Ending reached. It is now in Extras > Endings."))
    return

label chapter_end(text):
    window hide
    scene black with fade
    call screen big_card(text)
    return

## Styles for the cards.
style card_frame:
    background Solid("#0c0810cc")
    padding (28, 14, 36, 14)
style card_place:
    font "fonts/Cinzel.ttf"
    size 24
    color "#e9dcc4"
style card_time:
    font "fonts/Spectral-Italic.ttf"
    size 20
    color "#b9a6c2"
style card_day:
    font "fonts/Cinzel.ttf"
    size 22
    color "#d9c48e"
style cue_text:
    font "fonts/Spectral-Italic.ttf"
    size 18
    color "#9c8aa8"
    xalign 0.02
    yalign 0.21
style banner_text:
    font "fonts/Cinzel.ttf"
    size 64
    color "#c9a24a"
    outlines [(2, "#000", 0, 0)]
    align (0.5, 0.35)
style big_title:
    font "fonts/Cinzel.ttf"
    size 52
    color "#efe3cf"
    xalign 0.5
    text_align 0.5
style big_subtitle:
    font "fonts/Spectral-Italic.ttf"
    size 28
    color "#b9a6c2"
    xalign 0.5
    text_align 0.5
