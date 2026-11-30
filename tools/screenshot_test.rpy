init 999 python:
    import os
    SYC_SCREENS = bool(os.environ.get("SYC_SCREENS"))

label syc_shot(name):
    $ renpy.pause(0.6, hard=True)
    $ renpy.screenshot("/tmp/shot_%s.png" % name)
    return

label splashscreen:
    if SYC_SCREENS:
        $ notebook[:] = ["The forest night. The monster struck me, ignored me, and took only Penelope.", "Safrene's windowsill: binding salts."]
        $ persistent.endings.add("Framed")
        scene bg forest_road_night
        $ location_card("The northern monster forest", "Night")
        $ show_day("Day 32")
        $ cue_music("the music-box lullaby, slowed")
        $ fx("Stay with me, little lord. {i}(through the glass){/i} Look at me. Look at my face. You're going to live, do you hear me? You're going to live.", interact=False)
        call syc_shot("say")
        $ th("Why her and not me? It hit me. It had me. And if not me, why not both of us?", interact=False)
        call syc_shot("thought")
        $ renpy.show_screen("choice", items=[renpy.ui.ChoiceReturn("a", 1, {}), renpy.ui.ChoiceReturn("b", 2, {})]) if False else None
        scene bg facility_deep_cage
        show cg chimera_penelope
        call syc_shot("cg")
        hide cg
        python:
            for s in ["main_menu", "save", "preferences", "notebook", "endings", "history", "about", "content_warning", "part_summary", "big_card"]:
                if s == "big_card":
                    renpy.show_screen(s, title="Chapter 3", subtitle="The Empty Seat")
                else:
                    renpy.show_screen(s)
                renpy.pause(0.6, hard=True)
                renpy.screenshot("/tmp/shot_%s.png" % s)
                renpy.hide_screen(s)
        $ renpy.quit()
    return
