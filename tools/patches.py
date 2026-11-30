# Targeted fixes to the exported script before conversion.
# Each entry: (chapter, old, new). Every old string must exist exactly once.
PATCHES = [
    # 1.9 motto: remember which way Tristan went
    ("ch1", "2. Only move your lips → trust -1", "2. Only move your lips → trust -1, moved_lips = true"),
    ("ch1", "If trust -1 (only moved lips):", "If moved_lips:"),
    ("ch1", "If trust +1:", "Otherwise:"),
    ("ch2", "If trust -1 in 1.9:", "If moved_lips:"),
    # 2.10 dance partner
    ("ch2", "1. Ask Safrene to dance → saf +2, courage +1", "1. Ask Safrene to dance → saf +2, courage +1, danced = safrene"),
    ("ch2", "2. Ask Laviene to dance → lav +2, saf -1", "2. Ask Laviene to dance → lav +2, saf -1, danced = laviene"),
    ("ch2", "3. Stay and talk with Helios → hel +1, easy_life +1", "3. Stay and talk with Helios → hel +1, easy_life +1, danced = helios"),
    # 3.2 giving up skips the room
    ("ch3", "3. Give up and go back to your room → easy_life +2; skip to 3.3", "3. Give up and go back to your room → easy_life +2"),
    ("ch3", "All paths except 3 continue:", "All paths continue:"),
    # 3.4 accepting Helios's help
    ("ch3", '1. "Thank you. I might." → hel +1, trust +1', '1. "Thank you. I might." → hel +1, trust +1, helios_help = true'),
    # 3.5 deduction pick
    ("ch3", "→ ester = framed, trust +1, selfishness +1", "→ ester = framed, trust +1, selfishness +1, ester_pick = 1"),
    ("ch3", "→ ester = saved, courage +1", "→ ester = saved, ester_pick = 2, courage +1"),
    ("ch3", "→ ester = framed, wrong +1, fear +1", "→ ester = framed, wrong +1, fear +1, ester_pick = 3"),
    ("ch3", "If ester = framed (choice 1):", "If ester_pick = 1:"),
    ("ch3", "If porter (choice 3):", "If ester_pick = 3:"),
    ("ch3", "If Tristan danced with Safrene:", "If danced = safrene:"),
    ("ch3", "If Tristan danced with Laviene:", "If danced = laviene:"),
    # 4.1 how the archive search is done
    ("ch4", '2. "Copy everything you can find and bring it to me tomorrow." → susp +1', '2. "Copy everything you can find and bring it to me tomorrow." → susp +1, archive_help = copies'),
    ("ch4", '3. "I\'ll bring friends to help you search." → susp +1, fri +1', '3. "I\'ll bring friends to help you search." → susp +1, fri +1, archive_help = friends'),
    ("ch4", "If friends (choice 3):", "If archive_help = friends:"),
    ("ch4", "If copies (choice 2):", "If archive_help = copies:"),
    ("ch4", "If hel 4 or more and Tristan accepted Helios's help in 3.4:", "All paths continue:\n\nIf hel 4 or more and helios_help:"),
    ("ch5", "If lav 4 or more and laviene = accepted:", "If+ lav 4 or more and laviene = accepted:"),
    ("ch5", "All paths continue:\n\n[BG: dorm_room_evening]", "All paths continue:\n\nAll paths continue:\n\n[BG: dorm_room_evening]"),
    ("ch5", "All paths continue:\n\n[SFX: stone grinding", "All paths continue:\n\nAll paths continue:\n\n[SFX: stone grinding"),
    ("ch5", "If not:", "Otherwise:"),
    ("ch5", "*I should go back down. Tonight.", "All paths continue:\n\n*I should go back down. Tonight."),
    # 5.1 / 5.2 Rudiger only speaks if he came
    ("ch5", "**Rudiger:** (if withR, behind me, very quietly) Young master. We can still go back.",
            "If withR:\n\n**Rudiger:** (behind me, very quietly) Young master. We can still go back.\n\nAll paths continue:"),
    ("ch5", "**Rudiger:** (if withR) Young master. Over there. The deepest cage. Something moved.",
            "If withR:\n\n**Rudiger:** Young master. Over there. The deepest cage. Something moved.\n\nAll paths continue:"),
    # 5.4 the guard's skip
    ("ch5", ' Skip to "When the footsteps are gone".', ""),
    ("ch5", "When the footsteps are gone, I take the document.", "All paths continue:\n\nWhen the footsteps are gone, I take the document."),
    # 5.5 Framed route after Rudiger is seen
    ("ch5", "Go to the Framed ending (4.5), with Rudiger's death added to the charges.", "→ rud_dead = true. Go to the Framed ending."),
    ("ch5", "→ rud_dead = true, lav +2, grief +3. The best ending is now nearly impossible.", "→ rud_dead = true, lav +2, grief +3"),
    # 5.5 final choice of Part 1
    ("ch5", "1. Go back down tonight, alone → go to the Dread ending\n2. Wait. Write everything down. Plan. → go to 5.6\n\nIf penny_freed, choice 1 leads to the Silenced ending instead: the deepest cage is ash, and the guard is waiting at the bottom of the stairs.",
            "1. Go back down tonight, alone\n2. Wait. Write everything down. Plan.\n\nIf 1:\n\nIf penny_freed:\n\nThe deepest cage is ash. And the guard is waiting at the bottom of the stairs.\n\nGo to the Silenced ending.\n\nOtherwise:\n\nGo to the Brother ending.\n\nAll paths continue:\n\nIf 2:\n\nGo to 5.6."),
    ("ch5", "(from the doorway, if rud 4 or more)", "(from the doorway)"),
    ("ch4", '"Thank you. I won\'t forget this." → librarian +1', '"Thank you. I won\'t forget this." → libr +1'),
    ("ch2", "If fred_bout = won or close:", "If fred_bout = won or fred_bout = close:"),
    ("ch5", "→ time +1", "→ time_spent +1"),
    ("ch5", "→ time +2", "→ time_spent +2"),
    ("ch1", "\n\nA shriek from the merit side of the board.", "\n\nAll paths continue:\n\nA shriek from the merit side of the board."),
    ("ch3", "\n\n[BG: dorm_room_night]\n\nI wake with my hand on my shoulder", "\n\nAll paths continue:\n\n[BG: dorm_room_night]\n\nI wake with my hand on my shoulder"),
    ("ch5", "\n\nI write one more letter before I sleep.", "\n\nAll paths continue:\n\nI write one more letter before I sleep."),
    ("ch5", "\n\nShe turns and walks into the trees", "\n\nAll paths continue:\n\nShe turns and walks into the trees"),
]
