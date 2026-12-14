## Plays the Prologue by itself and saves a small screenshot every 1.2 seconds,
## so the staging can be checked without sitting through it.
## Copy into game/, run with SYC_PROSHOTS=<folder>, then delete it again.
## CI does this in the "Prologue preview shots" step.

init 999 python:
    import os
    _PS = os.environ.get("SYC_PROSHOTS")
    _pro_shot_n = [0]

    def _pro_shot():
        _pro_shot_n[0] += 1
        data = renpy.screenshot_to_bytes((640, 360))
        with open(os.path.join(_PS, "p%03d.png" % _pro_shot_n[0]), "wb") as f:
            f.write(data)

    if _PS:
        _preferences.text_cps = 0
        _preferences.afm_enable = True
        _preferences.afm_time = 3
        config.afm_characters = 100000
        config.afm_bonus = 100000

        def _pro_menu(items, *a, **k):
            for it in items:
                v = it[1]
                if v is not None:
                    return v.value if hasattr(v, "value") else v
        renpy.exports.display_menu = _pro_menu
        renpy.display_menu = _pro_menu
        store.menu = _pro_menu

        def _pro_label(name, abnormal):
            if name in ("prologue_done", "chapter1") or name.startswith("_main_menu"):
                _pro_shot()
                os._exit(0)
        config.label_callback = _pro_label
        _test_start = "pro_shots_begin"
        notebook_auto = True

screen pro_shotter():
    zorder 2000
    if _PS:
        timer 1.2 repeat True action Function(_pro_shot)

label pro_shots_begin:
    show screen pro_shotter
    jump prologue
