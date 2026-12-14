## Psycofancy UI. Hand-written so it needs no generated GUI images:
## everything is drawn from solid colours and the two fonts in game/fonts.

init offset = -2

init python:
    gui.init(1280, 720)
    config.thumbnail_width = 256
    config.thumbnail_height = 144

define C_INK = "#0c0810"
define C_PANEL = "#140d19"
define C_LINE = "#5c3f5f"
define C_TEXT = "#ece2d2"
define C_DIM = "#8f7f97"
define C_ACCENT = "#c9a24a"
define C_HOVER = "#f2d98a"

define F_TITLE = "fonts/Cinzel.ttf"
define F_BODY = "fonts/CrimsonText-Regular.ttf"
define F_NAME = "fonts/IMFellEnglishSC.ttf"

init python:
    style.default.font = F_BODY
    style.default.size = 26
    style.default.color = C_TEXT
    style.default.language = "western"
    config.font_replacement_map["fonts/Spectral-Regular.ttf", False, True] = ("fonts/Spectral-Italic.ttf", False, False)
    config.font_replacement_map["fonts/Spectral-Regular.ttf", True, False] = ("fonts/Spectral-SemiBold.ttf", False, False)
    config.font_replacement_map["fonts/Spectral-Regular.ttf", True, True] = ("fonts/Spectral-SemiBoldItalic.ttf", False, False)
    config.font_replacement_map["fonts/CrimsonText-Regular.ttf", False, True] = ("fonts/CrimsonText-Italic.ttf", False, False)
    config.font_replacement_map["fonts/CrimsonText-Regular.ttf", True, False] = ("fonts/CrimsonText-SemiBold.ttf", False, False)
    config.font_replacement_map["fonts/CrimsonText-Regular.ttf", True, True] = ("fonts/CrimsonText-SemiBoldItalic.ttf", False, False)

################################################################################
## Say
################################################################################

screen say(who, what):
    style_prefix "say"

    window:
        id "window"

        if who is not None:
            text who id "who" style "say_label"

        text what id "what" style "say_dialogue"

        ## Write this line (or the clue in it) into the notebook.
        textbutton _("{font=DejaVuSans.ttf}\u270e{/font} Note"):
            style "note_button"
            text_style "note_button_text"
            action Function(take_note)
            xalign 0.985 ypos 12

    key "n" action Function(take_note)

    ## The first clue of the game asks once.
    if nb_show_tutorial():
        use note_tutorial

style window:
    xfill True
    yalign 1.0
    ysize 210
    background Fixed(Solid("#08050bdd"), Transform(Solid(C_LINE), ysize=1))
    padding (0, 0)

style say_window is window
style note_button:
    padding (10, 4)
style note_button_text:
    font F_TITLE
    size 18
    color "#8f7f97"
    hover_color C_HOVER
style say_label:
    font F_NAME
    size 30
    color C_ACCENT
    xpos 150
    ypos 14
style say_dialogue:
    font F_BODY
    xpos 150
    xsize 980
    ypos 56
    size 28
    line_spacing 4
    adjust_spacing False

style say_thought is say_dialogue

style thought_window:
    background Fixed(Solid("#0d0814dd"), Transform(Solid("#3e2c4a"), ysize=1))

init python:
    config.character_id_prefixes.append("namebox")

################################################################################
## Choice
################################################################################

screen choice(items):
    style_prefix "choice"

    add Solid("#00000066")
    vbox:
        for i in items:
            textbutton i.caption action i.action
    ## Check your notes before choosing.
    textbutton _("Check notebook"):
        action ShowMenu("notebook")
        xalign 0.97 yalign 0.04
        text_font F_TITLE text_size 20 text_color "#a493ab" text_hover_color C_HOVER

style choice_vbox:
    xalign 0.5
    yalign 0.42
    spacing 14

style choice_button:
    xsize 900
    padding (28, 14)
    background Fixed(Solid("#120b18e6"), Transform(Solid(C_LINE), xsize=3))
    hover_background Fixed(Solid("#2a1830f0"), Transform(Solid(C_ACCENT), xsize=3))
    insensitive_background Solid("#0a070dcc")

style choice_button_text:
    size 24
    color C_TEXT
    hover_color C_HOVER
    insensitive_color "#5d5363"
    xalign 0.0
    text_align 0.0

################################################################################
## Quick menu
################################################################################

screen quick_menu():
    zorder 100
    if quick_menu:
        hbox:
            style_prefix "quick"
            xalign 0.5
            yalign 1.0
            yoffset -6
            textbutton _("Back") action Rollback()
            textbutton _("History") action ShowMenu("history")
            textbutton _("Notebook") action ShowMenu("notebook")
            textbutton _("Note") action Function(take_note)
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Save") action ShowMenu("save")
            textbutton _("Q.Save") action QuickSave()
            textbutton _("Q.Load") action QuickLoad()
            textbutton _("Menu") action ShowMenu("preferences")

init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_hbox:
    spacing 22
style quick_button:
    padding (4, 2)
style quick_button_text:
    font F_TITLE
    size 15
    color "#7d6d86"
    hover_color C_HOVER
    selected_color C_ACCENT

style quick_button_text:
    variant "small"
    size 22

style quick_hbox:
    variant "small"
    spacing 26

################################################################################
## Main menu & navigation
################################################################################

## Title screen: the forest, Penny, and her face follows the buttons.
image menu_bg = Transform("images/prologue/forest_nightmare.png", matrixcolor=TintMatrix("#c4cdf0") * SaturationMatrix(0.8) * BrightnessMatrix(-0.05))
image menu_penny_full = "images/menu/penny_full.png"
image menu_penny_happy = "images/prologue/penny_bust_smiling.png"
image menu_penny_pout = "images/prologue/penny_bust_pouting.png"
image menu_penny_neutral = "images/prologue/penny_bust_neutral.png"
image menu_penny_smug = "images/prologue/penny_bust_smug.png"

transform menu_drift:
    subpixel True
    xalign 0.0 yalign 0.5
    linear 45.0 xalign 1.0
    linear 45.0 xalign 0.0
    repeat

## Full body stands in the trees; a hovered button swaps in that face (bust).
transform menu_penny_pos(face):
    subpixel True
    xanchor 0.5 yanchor 1.0 xpos (0.70 if face == "happy" else 0.76)
    ypos (1.06 if face == "full" else 1.02)
    zoom (0.6 if face == "full" else 0.5)
    on show:
        alpha 0.0
        linear 0.25 alpha 1.0
    on hide:
        linear 0.2 alpha 0.0

screen main_menu():
    tag menu
    default face = "full"

    add "menu_bg" at menu_drift
    add "vignette_cine"
    add "film_grain" alpha 0.04
    showif face == "full":
        add "menu_penny_full" at menu_penny_pos("full")
    showif face == "happy":
        add "menu_penny_happy" at menu_penny_pos("happy")
    showif face == "pout":
        add "menu_penny_pout" at menu_penny_pos("pout")
    showif face == "neutral":
        add "menu_penny_neutral" at menu_penny_pos("neutral")
    showif face == "smug":
        add "menu_penny_smug" at menu_penny_pos("smug")

    vbox:
        xpos 90
        ypos 110
        spacing 4
        text "PSYCOFANCY" font F_TITLE size 78 color C_TEXT outlines [(3, "#00000088", 0, 0)]
        text _("A very happy dystopia") font "fonts/CrimsonText-Italic.ttf" size 30 color "#c3b5cc" outlines [(2, "#00000088", 0, 0)]

    vbox:
        style_prefix "mainnav"
        xpos 90
        ypos 290
        spacing 0
        textbutton _("Begin") action Start() hovered SetScreenVariable("face", "happy") unhovered SetScreenVariable("face", "full")
        textbutton _("Continue") action ShowMenu("load") hovered SetScreenVariable("face", "happy") unhovered SetScreenVariable("face", "full")
        textbutton _("Notebook") action ShowMenu("notebook") hovered SetScreenVariable("face", "smug") unhovered SetScreenVariable("face", "full")
        textbutton _("Settings") action ShowMenu("preferences") hovered SetScreenVariable("face", "neutral") unhovered SetScreenVariable("face", "full")
        textbutton _("Endings") action ShowMenu("endings")
        textbutton _("About") action ShowMenu("about")
        if renpy.variant("pc") or renpy.variant("web"):
            textbutton _("Quit") action Quit(confirm=False) hovered SetScreenVariable("face", "pout") unhovered SetScreenVariable("face", "full")

    text "v[config.version] · playtest build" size 16 color "#8a7d92" xalign 0.985 yalign 0.985

style mainnav_button:
    padding (0, 4)
style mainnav_button_text:
    font F_TITLE
    size 30
    color "#c8b9cf"
    hover_color C_HOVER
    outlines [(2, "#00000099", 0, 0)]

screen navigation():
    vbox:
        style_prefix "nav"
        xpos 50
        yalign 0.5
        spacing 6
        if main_menu:
            textbutton _("Begin") action Start()
        else:
            textbutton _("History") action ShowMenu("history")
            textbutton _("Notebook") action ShowMenu("notebook")
            textbutton _("Save") action ShowMenu("save")
        textbutton _("Load") action ShowMenu("load")
        textbutton _("Settings") action ShowMenu("preferences")
        textbutton _("Endings") action ShowMenu("endings")
        textbutton _("About") action ShowMenu("about")
        if not main_menu:
            textbutton _("Title screen") action MainMenu()
        if renpy.variant("pc"):
            textbutton _("Quit") action Quit(confirm=not main_menu)
        null height 20
        textbutton _("Return") action Return()

style nav_button:
    padding (0, 3)
style nav_button_text:
    font F_TITLE
    size 22
    color "#a493ab"
    hover_color C_HOVER
    selected_color C_ACCENT

screen game_menu(title):
    style_prefix "game_menu"

    add Solid("#07050af2")
    add Transform(Solid(C_LINE), xsize=1, xpos=260)

    use navigation

    text title font F_TITLE size 34 color C_ACCENT xpos 300 ypos 36

    frame:
        background None
        xpos 300
        ypos 100
        xsize 930
        ysize 590
        transclude

    key "game_menu" action Return()

################################################################################
## Save / Load
################################################################################

screen save():
    tag menu
    use file_slots(_("Save"))

screen load():
    tag menu
    use file_slots(_("Load"))

screen file_slots(title):
    use game_menu(title):
        vbox:
            spacing 14
            hbox:
                spacing 18
                textbutton _("<") action FilePagePrevious() style "page_button"
                if config.has_autosave:
                    textbutton _("Auto") action FilePage("auto") style "page_button"
                if config.has_quicksave:
                    textbutton _("Quick") action FilePage("quick") style "page_button"
                for page in range(1, 7):
                    textbutton "[page]" action FilePage(page) style "page_button"
                textbutton _(">") action FilePageNext() style "page_button"

            grid 3 2:
                spacing 16
                for i in range(6):
                    $ slot = i + 1
                    button:
                        style "slot_button"
                        action FileAction(slot)
                        has vbox
                        spacing 6
                        add FileScreenshot(slot) xsize 256 ysize 144
                        text FileTime(slot, format=_("{#file_time}%d %b %Y, %H:%M"), empty=_("empty")) size 17 color C_DIM
                        text FileSaveName(slot) size 17
                        key "save_delete" action FileDelete(slot)

style page_button:
    padding (6, 2)
style page_button_text:
    font F_TITLE
    size 20
    color C_DIM
    hover_color C_HOVER
    selected_color C_ACCENT
style slot_button:
    padding (12, 12)
    background Solid("#140d19")
    hover_background Solid("#24152b")

################################################################################
## Preferences
################################################################################

screen preferences():
    tag menu
    use game_menu(_("Settings")):
        vbox:
            spacing 22
            hbox:
                spacing 60
                if renpy.variant("pc") or renpy.variant("web"):
                    vbox:
                        style_prefix "pref"
                        label _("Display")
                        textbutton _("Window") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")
                vbox:
                    style_prefix "pref"
                    label _("Skip")
                    textbutton _("Unseen text") action Preference("skip", "toggle")
                    textbutton _("After choices") action Preference("after choices", "toggle")
                vbox:
                    style_prefix "pref"
                    label _("Playtest")
                    textbutton _("Show sound cues") action ToggleField(persistent, "show_cues")

            vbox:
                style_prefix "slider"
                label _("Text speed") style "pref_label"
                bar value Preference("text speed") style "pref_bar"
                label _("Auto-forward time") style "pref_label"
                bar value Preference("auto-forward time") style "pref_bar"
                label _("Music volume") style "pref_label"
                bar value Preference("music volume") style "pref_bar"
                label _("Sound volume") style "pref_label"
                bar value Preference("sound volume") style "pref_bar"

style pref_vbox:
    spacing 4
style pref_label:
    top_margin 6
style pref_label_text:
    font F_TITLE
    size 22
    color C_ACCENT
style pref_button:
    padding (0, 2)
style pref_button_text:
    size 22
    color C_DIM
    hover_color C_HOVER
    selected_color C_TEXT
style slider_vbox:
    spacing 6
style slider_slider:
    xsize 520
style pref_bar:
    xsize 520
    ysize 18
    left_bar Solid(C_ACCENT)
    right_bar Solid("#2a1f30")
    hover_left_bar Solid(C_HOVER)
    thumb None

################################################################################
## History
################################################################################

define config.history_length = 250

screen history():
    tag menu
    predict False
    use game_menu(_("History")):
        viewport:
            yinitial 1.0
            scrollbars "vertical"
            mousewheel True
            draggable True
            vbox:
                spacing 14
                for h in _history_list:
                    vbox:
                        if h.who:
                            text h.who font F_TITLE size 19 color C_ACCENT
                        text h.what size 22 substitute False
                if not _history_list:
                    text _("Nothing yet.") color C_DIM

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art", "i", "b" }

################################################################################
## Notebook and endings
################################################################################

screen endings():
    tag menu
    use game_menu(_("Endings")):
        vbox:
            spacing 22
            text _("Part One has three bad endings and one way through. Endings you reach stay unlocked.") color C_DIM size 22
            for name, where in ENDING_NAMES:
                hbox:
                    spacing 24
                    if name in persistent.endings:
                        text name font F_TITLE size 28 color C_TEXT min_width 220
                        text where size 22 color C_DIM
                    else:
                        text "???" font F_TITLE size 28 color "#4d4054" min_width 220
                        text where size 22 color "#4d4054"

screen about():
    tag menu
    use game_menu(_("About")):
        vbox:
            spacing 14
            text "[config.name!t] · v[config.version]" font F_TITLE size 28
            text "[gui.about!t]" size 22
            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].") size 20 color C_DIM

################################################################################
## Content warning and Part 1 summary
################################################################################

## First screen on every launch.
screen art_notice():
    modal True
    add Solid("#000")
    text _("The arts used here are neither artificial,\nnor is the artist intelligent."):
        font "fonts/CrimsonText-Italic.ttf" size 38 color "#e6dccb"
        text_align 0.5 xalign 0.5 yalign 0.47 line_spacing 10
        at splash_text
    key "dismiss" action Return()
    timer 5.0 action Return()

## Second screen: the content warning.
screen content_warning():
    modal True
    add Solid("#000")
    vbox:
        align (0.5, 0.46)
        spacing 28
        xsize 920
        at splash_text
        text _("Content warning") font F_TITLE size 42 color C_ACCENT xalign 0.5
        text _("Psycofancy is a horror story. It contains body horror, blood and gore, the death and disappearance of a child, and depictions of panic attacks and nightmares.") size 28 text_align 0.5 xalign 0.5
        text _("Player discretion is advised.") font "fonts/CrimsonText-Italic.ttf" size 26 color "#c3b5cc" xalign 0.5
        text _("Click or tap to continue.") size 20 color C_DIM xalign 0.5
    key "dismiss" action Return()

transform splash_text:
    on show:
        alpha 0.0
        linear 1.2 alpha 1.0
    on hide:
        linear 0.8 alpha 0.0

screen part_summary():
    modal True
    add Solid("#07050a")
    vbox:
        xpos 80
        ypos 50
        spacing 10
        text _("End of Part One · what you carry forward") font F_TITLE size 32 color C_ACCENT
        hbox:
            spacing 60
            vbox:
                spacing 4
                text _("Choices") font F_TITLE size 22 color C_DIM
                for k, v in [
                        ("Laviene", laviene), ("Ester", ester), ("Librarian", librarian),
                        ("Meriel kept safe", mer_safe), ("Rudiger came below", withR),
                        ("Took the sun seal", took_seal), ("Took the book of names", took_book),
                        ("The guard saw Rudiger", guard_saw), ("Penelope at peace", penny_freed),
                        ("Told Helios (Ch 3)", told_helios), ("Told Helios everything (Ch 5)", told_helios_all),
                        ("Wrong deductions", wrong), ("Suspicion", susp)]:
                    text "[k]: [v!q]" size 20
            vbox:
                spacing 4
                text _("Tristan") font F_TITLE size 22 color C_DIM
                for k in ["courage", "fear", "selfishness", "easy_life", "trust", "notice", "insomnia", "guilt", "grief"]:
                    text "[k]: " + str(getattr(store, k)) size 20
            vbox:
                spacing 4
                text _("Bonds") font F_TITLE size 22 color C_DIM
                for k, lbl in [("rud", "Rudiger"), ("hel", "Helios"), ("saf", "Safrene"), ("lav", "Laviene"),
                        ("noz", "Nozel"), ("mer", "Meriel"), ("fri", "Fredrich"), ("mom", "Mother"),
                        ("fam", "Father"), ("prof", "Diplomacy prof.")]:
                    text lbl + ": " + str(getattr(store, k)) size 20
        null height 6
        text (_("Clues written in the notebook: %d of %d") % (clues_found, CLUE_TOTAL)) size 22 color C_TEXT
        null height 6
        text _("Thank you for playing. Please tell Arefin what you thought!") size 22 color C_DIM
    textbutton _("Return to the title screen") action Return() xalign 0.95 yalign 0.95 text_font F_TITLE text_color C_ACCENT text_hover_color C_HOVER

################################################################################
## System screens
################################################################################

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    add Solid("#000000aa")
    frame:
        background Solid(C_PANEL)
        padding (40, 30)
        align (0.5, 0.5)
        vbox:
            spacing 26
            text _(message) xalign 0.5 text_align 0.5
            hbox:
                xalign 0.5
                spacing 80
                textbutton _("Yes") action yes_action text_font F_TITLE text_hover_color C_HOVER
                textbutton _("No") action no_action text_font F_TITLE text_hover_color C_HOVER
    key "game_menu" action no_action

screen skip_indicator():
    zorder 100
    text _("Skipping >>>") font F_TITLE size 18 color C_ACCENT xpos 20 ypos 14

screen notify(message):
    zorder 100
    timer 2.5 action Hide("notify")
    text "[message!tq]" font F_TITLE size 18 color C_ACCENT xalign 0.98 ypos 60 at card_fade

screen input(prompt):
    window:
        vbox:
            xpos 150
            ypos 30
            text prompt
            input id "input"

screen nvl(dialogue, items=None):
    window:
        background Solid("#000000cc")
        yfill True
        vbox:
            xpos 120
            ypos 60
            spacing 10
            for d in dialogue:
                hbox:
                    spacing 20
                    if d.who is not None:
                        text d.who id d.who_id
                    text d.what id d.what_id
            if items:
                for i in items:
                    textbutton i.caption action i.action

## Phone layout: larger text, taller textbox.
style window:
    variant "small"
    ysize 260
style say_label:
    variant "small"
    xpos 60
    size 30
style say_dialogue:
    variant "small"
    xpos 60
    xsize 1160
    size 31
style choice_button:
    variant "small"
    xsize 1100
style choice_button_text:
    variant "small"
    size 30
