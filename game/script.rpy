## Entry point. The story itself lives in prologue.rpy and chapter1-5.rpy,
## which are generated from the script doc by tools/convert.py.

label start:
    scene black
    window hide
    call screen content_warning
    jump prologue

label part1_end:
    window hide
    scene black with Fade(1.0, 0.5, 1.0)
    call screen part_summary
    return
