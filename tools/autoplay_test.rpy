init 999 python:
    import os, random
    if os.environ.get("SYC_AUTOTEST"):
        random.seed(int(os.environ.get("SYC_SEED", "1")))
        _log = open(os.environ["SYC_LOG"], "a")
        _orig_menu = renpy.exports.display_menu
        def _auto_menu(items, *a, **k):
            opts = [(l, v) for (l, v) in items if v is not None and getattr(v, "value", v) is not None]
            # items: list of (label, value) where value may be a MenuEntry/ChoiceReturn
            ch = [it for it in items if it[1] is not None]
            pick = random.choice(ch)
            _log.write("MENU %s -> %s\n" % (renpy.get_filename_line(), pick[0][:60])); _log.flush()
            v = pick[1]
            return v.value if hasattr(v, "value") else v
        renpy.exports.display_menu = _auto_menu
        renpy.display_menu = _auto_menu
        store.menu = _auto_menu
        config.skipping = "fast"
        config.allow_skipping = True
        _preferences.skip_unseen = True
        _preferences.skip_after_choices = True
        config.fast_skipping = True
        config.developer = True
        config.label_callback = lambda name, abnormal: (_log.write("LABEL %s\n" % name), _log.flush())
        def _auto_call_screen(name, *a, **k):
            _log.write("SCREEN %s\n" % name); _log.flush()
            if name == "part_summary":
                renpy.hide_screen(name)
            return None
        renpy.call_screen = _auto_call_screen
        renpy.exports.call_screen = _auto_call_screen
        def _say(who, what, *a, **k):
            pass
        config.say_allow_dismiss = None

init 999 python:
    if os.environ.get("SYC_AUTOTEST"):
        _started = [False]
        def _lc(name, abnormal):
            _log.write("LABEL %s\n" % name); _log.flush()
            renpy.config.skipping = "fast"
            _preferences.skip_unseen = True
            if name in ("start",):
                _started[0] = True
            if _started[0] and name.startswith("_main_menu"):
                _log.write("END\n"); _log.close()
                os._exit(0)
        config.label_callback = _lc

init 999 python:
    if os.environ.get("SYC_AUTOTEST"):
        _test_start = "start"
        notebook_auto = True

init 999 python:
    if os.environ.get("SYC_AUTOTEST"):
        import renpy.character as _rc
        _cnt = [0]
        def _ds(who, what, *a, **k):
            _cnt[0] += 1
            renpy.substitute(what)
            return None
        _rc.display_say = _ds
        renpy.exports.with_statement = lambda *a, **k: None
        renpy.with_statement = renpy.exports.with_statement
