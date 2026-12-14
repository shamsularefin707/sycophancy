## Chapter 5 — generated from the script doc by tools/convert.py. Do not edit by hand;
## fix the script or tools/patches.py and re-run the converter.

label chapter5:
    call chapter_card("Chapter 5: Beneath the Laboratory")

label s5_1:
    $ location_card("Hollustia Academy, the alchemy hall", "Midnight")
    scene bg alchemy_hall_night with dissolve
    $ cue_music("infiltration theme, a heartbeat drum under held strings")
    $ show_day("Day 49")
    "We argue about it at the eleventh bell, in whispers, in my room. I lose, exactly as Rudiger promised."
    menu:
        "\"Fine. Come. Stay behind me.\"":
            $ c_chapter5_1 = 1
            $ withR = True
            $ rud += 1
        "\"No. If I'm not back by dawn, ride north and tell Father everything.\"":
            $ c_chapter5_1 = 2
            $ withR = False
            $ courage += 1
            $ fear += 1
    if c_chapter5_1 == 1:
        ru "{i}(already buckling his sword belt){/i} I'll stay behind you. Until the moment I don't."
    if c_chapter5_1 == 2:
        ru "{i}(very still){/i} Young master."
        tr "That's an order, Rudiger. The first one I've ever given you."
        "He looks at me for a long time. Then he bows, properly, the way a servant bows to a lord. He has never once bowed to me like that."
        ru "Dawn. Not a minute after."
    if confined:
        th "The Headmaster's punishment, after Laviene told the inquiry she saw me in the west wing: I'm not allowed out of the east wing after the eighth bell. The guard checks the beds on his rounds."
        "{i}Confined to the east wing after the eighth bell. If they find my bed empty, that's the end of me here, whatever else happens tonight.{/i}{i} {/i}"
        $ susp += 1
    "The first bell after midnight. Out of the window, the guard's lantern starts down the east wing, as Laviene said it would. The alchemy yard is empty."
    $ cue_sfx("a latch, soft footsteps on cobbles")
    "The side door of the alchemy hall isn't locked. Of course it isn't. The cleaner went in through it two nights ago and nobody came out."
    "Inside, the hall at midnight smells of copper and old smoke. Benches, burners, racks of glass, all silver-grey in the moonlight from the high windows."
    "The bench where I made binding salts for the entrance exam is the third on the left. Someone has left a flask on it, half full."
    "The storeroom is at the back. Shelves of reagents floor to ceiling. Ash-ore, bitterroot, acid, all in jars with brass lids."
    "And on the floor by the far wall, in a neat curved arc, a fine grey crust. Binding salts. Swept, but not well enough."
    th "As if something heavy swings open there. Again and again."
    if librarian == "alive":
        th "The builder's plan. A stair behind the far wall. The masons' note said \"bricked over\". But the plan showed a lever in the third shelf from the floor, at the height of a man's hip."
        "I find it behind a jar of bitterroot: an iron ring, black with age and shiny with use. I pull."
    if librarian == "dead":
        th "No plan. No map. Just the arc on the floor and the light under the grate."
        menu:
            "Search the shelves along the wall":
                $ c_chapter5_2 = 1
                $ time_spent += 1
            "Press the stones inside the arc":
                $ c_chapter5_2 = 2
                $ time_spent += 2
            "Follow the salt dust to where it's thickest":
                $ c_chapter5_2 = 3
                $ notice += 1
        if c_chapter5_2 in (1, 2):
            "It takes too long. Every jar I lift clinks. Every breath sounds like a shout. Finally, behind a jar of bitterroot, my fingers find an iron ring, black with age and shiny with use."
        if c_chapter5_2 == 3:
            "The dust is thickest at the base of one shelf, where a heavy foot has turned again and again. Just above it, behind a jar of bitterroot: an iron ring, black with age and shiny with use."
    $ cue_sfx("stone grinding on stone, a long, low groan")
    "The wall swings inward."
    "Stairs. Old and dry and narrow, going down further than any cellar should. A breath of air comes up out of the dark. Warm. Too warm, like the breath of something asleep."
    if withR:
        ru "{i}(behind me, very quietly){/i} Young master. We can still go back."
    th "We can. That's the worst part. We always can."
    "The whole section of wall has turned on a hidden pivot, shelves and jars and all, like a door in a children's story. Behind it, the stone is darker, older, untouched by any mason who rebuilt the hall above."
    "I take a lantern from the nearest bench and light it with shaking hands. The flame shows the first steps: grey stone, worn into a shallow dip in the middle by more feet than I want to think about."
    if withR:
        "Rudiger wedges a jar of ash-ore into the gap so the wall can't swing shut behind us. Then he draws his sword, and nods."
    if not (withR):
        "I wedge a jar of ash-ore into the gap so the wall can't swing shut behind me. Nobody nods. Nobody is here to nod."
    "I put one foot on the first step. It holds."
    "I go in."

label s5_2:
    $ location_card("Beneath the academy", "Midnight")
    scene bg stair_descent with dissolve
    $ cue_music("the music-box lullaby, distant, slowed, as if heard through stone")
    "I count the steps. It's the only thing that stops my legs shaking."
    "One hundred and four. One hundred and five."
    "The air grows warmer. The walls are cut stone at first, then rough rock, and then, somewhere past the two hundredth step, they stop being stone at all."
    scene bg roots_cavern with dissolve
    $ cue_sfx("a deep, slow creak, like timber in wind")
    "Roots."
    "Vast, grey, dead roots, thick as towers, threaded through the earth in every direction, above us and below us and beside us. They're smooth and pale and dry, like the bones of something that once filled the whole sky."
    "I put my hand against one. It's warm. And under my palm, so faint I might be imagining it, there's a pulse. Not a heartbeat. Slower. Like a tide."
    th "This is a tree. This was a tree. A tree so big its dead roots are bigger than the academy above them."
    $ clue("Beneath the alchemy hall: a cavern of vast dead roots, grey as bone and faintly warm, with a slow pulse like a tide.")
    th "What kind of tree grows roots like this? And what kind of thing would build a cellar inside its corpse?"
    "Between the roots, someone has built rooms."
    scene bg facility_main with dissolve
    $ cue_music("facility theme, low hum, dripping water")
    "Iron cages, a dozen at least, set into the gaps between the roots. Long desks covered in papers. Shelves of jars I don't let myself look at closely, because the first one I glance at holds something small and curled, and pale, and that's enough."
    "Lamps burn along the desks, and a small cask of lamp oil stands beside the nearest one, its tap still dripping. Somebody was here not long ago."
    $ inv_chapter5_3 = set()
    while len(inv_chapter5_3) < 3:
        menu:
            "The open journal on the nearest desk" if "1" not in inv_chapter5_3:
                $ inv_chapter5_3.add("1")
                "The journal is open at today's date. The hand is small, neat and tidy, the hand from the margins in the archive."
                th "Subject forty-one. Pale lineage. Mana response strong. Body holding past threshold. Retained for the master."
                "{i}Subject forty-two. Pale lineage. {/i}{i}Response weak. Unfit for the vessel. Drained and prepared for the master's table. Remains to the furnace.{/i}"
                th "Drained. Prepared. For someone's table."
                th "They aren't just killing them. Someone is eating them."
                $ clue("Facility journal, in the margin-writer's hand: \"Subject forty-one. Pale lineage. Mana response strong. Retained for the master.\" \"Subject forty-two... Rendered.\"")
                "My stomach turns over."
            "The ledger in the iron box" if "2" not in inv_chapter5_3:
                $ inv_chapter5_3.add("2")
                "An iron box with its lid propped open. Inside, a ledger: dates in one column, names in the next, places in the third. Hundreds of entries. Thousands."
                "The last line is in fresh ink."
                th "Day 30. Demetive, S. Hollustia. Received."
                th "Received. Like a parcel. Like a delivery."
                th "Day thirty. The night of the festival."
                "I turn back the pages with shaking fingers, years at a time, until the ink goes brown."
                th "Gullielmo, P. Northern road. Received."
                $ clue("Facility ledger: \"Day 30. Demetive, S. Hollustia. Received.\" And ten years ago: \"Gullielmo, P. Northern road. Received.\"")
                "The date is ten years ago."
                $ fear += 1
                $ courage += 1
            "The empty cage at the end of the row" if "3" not in inv_chapter5_3:
                $ inv_chapter5_3.add("3")
                "The last cage in the row is empty and freshly scrubbed. The straw is new. The bars are wet. It smells of the same strong soap as Safrene's room."
                "Caught on a rough edge of the iron, where the scrubbing brush couldn't reach, there's a single hair. Long, and grey-white."
                "And beside it, snagged on the same edge, a short thread of pale blue silk."
                th "Her ribbon was in Ester's locker. Bone dry. Pressed flat."
                $ clue("The last cage: freshly scrubbed. A grey-white hair and a thread of pale blue silk caught on the bars.")
                th "Because they took it off her here, and washed it, and ironed it, and carried it back up those stairs."
            "The small leather book on the far desk" if "4" not in inv_chapter5_3:
                $ inv_chapter5_3.add("4")
                "On the far desk, set apart from the papers as if someone has been reading it with interest, there's a small leather notebook, worn soft at the corners."
                "I know it before I touch it. Safrene's mother's book. The names."
                "Someone has added to it. In the margin beside each of Safrene's mother's names, in that same small, neat hand, there's a tick. As if checking the list against their own."
                menu:
                    "Take the book":
                        $ c_chapter5_4 = 1
                        $ took_book = True
                        $ notice += 1
                    "Leave it exactly where it was":
                        $ c_chapter5_4 = 2
                        $ fear += 1
                if c_chapter5_4 == 1:
                    "I put it inside my coat, against my chest, next to the scrap of runes. It feels heavier than it is."
                if c_chapter5_4 == 2:
                    th "If it's gone, they'll know someone was here. I leave it. I hate myself for leaving it."
                $ clue("Safrene's mother's book of names, on a desk in the facility. Someone has ticked every name.")
    if withR:
        ru "Young master. Over there. The deepest cage. Something moved."

label s5_3:
    $ location_card("Beneath the academy, the deepest cage", "Midnight")
    scene bg facility_deep_cage with dissolve
    $ cue_music("none. Only breathing.")
    "The deepest cage is set into the base of the largest root, where the wood splits and curves like a ribcage around it."
    "Something shifts in the dark behind the bars."
    "It is too large. Its limbs are too many, and they bend in places limbs shouldn't. Its skin is grey and ridged, like the roots, as if it grew here. When it moves, it makes a sound like a lock clicking shut."
    th "Click."
    th "The forest road. The thing in the carriage door. That sound."
    "On the end of each of its longest limbs, three claws. Long. Curved. Parallel."
    th "Three ridges, shoulder to back."
    th "Three gouges in the stone outside Safrene's window."
    "Then it turns toward the lamplight, and I see its face."
    show cg chimera_penelope with dissolve
    $ cue_music("the music-box lullaby, a single bar, then silence")
    "It's a child's face. Set into all that grey and wrong, small and pale and perfectly still, as if it's been placed there carefully, the way you'd set a jewel in a ring."
    "Grey-white hair, matted, falling to where its shoulders should be."
    "The round chin Mother used to pinch whenever Penny lied about the honey cakes."
    "And on the brow, a small white scar, the shape of a crescent moon. From the swing in the manor orchard, the summer she was four, when she let go at the top because she wanted to see if she could fly."
    th "Penelope."
    "Its eyes open. They're her eyes. They have always been her eyes."
    "And its lips move, very slowly, and the sound that comes out is soft and childish and almost a song."
    chm "{i}(a wet, broken hum, barely sound at all){/i} Thhh... ffff... thhh... sss..."
    th "Thirty-four. Thirty-five. Thirty-six. I know the shape of those sounds. I counted trees beside them for two days on the forest road."
    $ cue_sfx("heartbeat, too fast, too loud")
    with vpunch
    th "Breathe. Breathe. Count. Count something. Count the bars. One. One. One."
    th "I can't. I can't find two."
    th "She's counting. She's still counting. Ten years in the dark under the ground and she's still counting the trees."
    th "One. One. Penny. One."
    if withR:
        "Rudiger's hand closes on my good shoulder, hard enough to hurt. The pain is real. It's something to hold on to."
        ru "Young master. Look at me. Not at her. Look at me."
        "I look at him. His face is white. He's crying. I've never seen Rudiger cry."
    if not (withR):
        "Nobody comes. Nobody holds me. I slide down the root to the floor with my back against the dead wood and my hands over my ears, and I count my own fingers, over and over, until there are ten of them again."
    menu:
        "Say her name":
            $ c_chapter5_5 = 1
            $ courage += 1
        "Reach through the bars":
            $ c_chapter5_5 = 2
            $ courage += 2
            $ fear += 1
        "Back away":
            $ c_chapter5_5 = 3
            $ fear += 2
    if c_chapter5_5 == 1:
        tr "Penny?"
        "The counting stops."
        "The thing goes completely still, every one of its limbs at once, like a held breath. The little face tilts. The way she used to tilt her head when she was listening for Mother's footsteps on the stairs."
        "Then it makes a sound. Not a word. Something that might, once, have been trying very hard to be one."
        chm "{i}(a grinding, wet sound){/i} Brrr... rrr...ooo.."
        chm "{i}(a hum that rises and falls like counting){/i} Thhh... irrr... tee... sss... sevvv..."
        th "I can barely make it out. Thirty-seven. She's still counting."
    if c_chapter5_5 == 2:
        "My hand is through the bars before I decide to move it."
        "It flinches back from me into the dark, all its limbs folding, and the little face turns away, the way she used to hide her face in Mother's skirts when a stranger came to the gate."
        "It makes a low, broken sound, like crying played backwards."
        "On the back of my hand, where it nearly touched me, there's nothing at all. It didn't hurt me. It could have. It didn't."
    if c_chapter5_5 in (1, 2):
        "Its lips move again, slowly. The little face strains, as if every sound costs it something it doesn't have."
        chm "{i}(a broken, wet whisper){/i} Kkk... iii... lll..."
        chm "Pll... sss... kkkill... mmmeee..."
        th "Kill me."
        th "Please. Kill me."
        "My hand finds the tinder kit at my belt before I've decided anything. Flint and steel. Felix makes every northern child carry one. \"The forest doesn't care if you're cold,\" he says."
        "And behind me, on the nearest desk, the cask of lamp oil I walked past on the way in. Still dripping."
        menu:
            "Burn her":
                $ c_chapter5_6 = 1
                $ penny_freed = True
                $ courage += 2
                $ insomnia += 3
            "You can't. Not her.":
                $ c_chapter5_6 = 2
                $ fear += 2
                $ guilt += 3
        if c_chapter5_6 == 1:
            "I fill an empty jar from the cask, walk back to the cage, and pour the oil through the bars. She doesn't flinch. She closes her eyes, the way she used to when Mother brushed her hair, as if it's something to be endured for a moment and then over."
            "The flint catches on the third strike."
            $ cue_sfx("fire")
            $ cue_music("the music-box lullaby, in tune, very quietly")
            "The fire climbs the grey ridged skin as if it has been waiting for this. The little face doesn't scream. It hums. Mother's lullaby, the one she sang in the carriage."
            "{i}Thirty-nine,{/i} I count for her, out loud. {i}Forty. Forty-one.{/i}"
            "I keep counting until there's nothing left in the cage to count for."
            if withR:
                "Rudiger holds me by both shoulders the whole time, so I can't go into the flames after her. I hate him for it. I will thank him for it for the rest of my life."
            "The dead roots around the cage don't catch. They only darken, as if they've seen this before."
            $ clue("I burned what was left of Penelope, at her asking. She hummed Mother's lullaby.")
            th "The smoke. Someone will smell the smoke."
        if c_chapter5_6 == 2:
            "The flint is in my hand. My hand won't move."
            tr "I'm sorry. Penny, I'm sorry. I can't. I can't."
            "The little face turns away from me, slowly, into the dark. After a while, the counting starts again. Softer this time. As if she's counting for herself now, because I won't."
            th "I left her in the forest. Now I've left her here."
    if c_chapter5_5 == 3:
        "I back away until a root stops me. Its eyes follow me the whole way. They are her eyes. They have always been her eyes."
        "I turn my head so I don't have to see them."
        th "Coward. Again. Ten years, and I'm still the boy on the carriage floor."
    $ clue("The deepest cage: a chimera with Penelope's face, her hair, her scar. It counts, the way she counted trees. It clicks, like the thing on the forest road.")

label s5_4:
    $ location_card("Beneath the academy", "The guard")
    $ cue_music("chase theme, low brass and drums")
    $ cue_sfx("footsteps on the stairs above. Heavy. Unhurried.")
    "Footsteps on the stairs."
    "Heavy. Unhurried. A man who has walked down these steps a thousand times and knows exactly how many there are."
    gu "{i}(from above){/i} Who's down here?"
    th "The guard. The dormitory guard. The one who \"sees her to the door\". The one who found the ribbon."
    "On the desk beside me, half under the journal, there's a folded document. Thick paper, cream-coloured, expensive. Sealed with red wax."
    "The seal is a sun. A sun with rays."
    "The direction on the outside is written in an elegant, old-fashioned hand, every long s drawn tall and looped. I've seen writing like that somewhere. I can't remember where."
    menu:
        "Hide behind the roots":
            $ c_chapter5_7 = 1
        "Grab the document and run for the stairs":
            $ c_chapter5_7 = 2
        "Run for the stairs now":
            $ c_chapter5_7 = 3
    if c_chapter5_7 == 1:
        "I press myself into the gap between two roots, into the warm dead wood, and make myself small. The way I did on the carriage floor."
        "The lantern comes down into the cavern. The guard walks past close enough that I smell the oil on his sword. Close enough that I could touch his boot."
        if withR:
            "Rudiger's hand on my arm, steady as a wall. We don't breathe. We wait together until the steps go past."
        if penny_freed:
            "He stops at the deepest cage and stands there for a long time, looking at what's left."
            "First, he lifts his lantern and turns slowly on the spot, looking into every gap between the roots. The light passes over my hiding place. It doesn't stop. Not quite."
            gu "{i}(very quietly){/i} Little one. Who did this to you?"
            "He doesn't sound angry. He sounds afraid."
            gu "The master will not be pleased."
            "He goes back up the stairs much faster than he came down."
        else:
            "He stops at the deepest cage. He doesn't seem afraid of what's inside it. He crouches and speaks to it through the bars, low and kind, the way you'd talk to a nervous horse."
            gu "Easy. Easy, little one. Not long now. The master's pleased with you."
            chm "{i}(a soft, broken hum){/i} Thhh... eee..."
            gu "That's right. Keep counting."
            "He checks the journal, writes something in it with the same small, neat hand, and climbs back up the stairs."
            th "The margin-writer. It was him. All along, it was him."
        "When the footsteps are gone, I take the document."
        $ took_seal = True
        $ clue("The guard writes in the small, neat hand from the archive margins. He spoke to the chimera kindly. \"The master's pleased with you.\"")
    if c_chapter5_7 == 2:
        if not (withR):
            jump ending_silenced
        if withR:
            "I snatch the document off the desk and run. The guard comes round the root with his blade already drawn, and Rudiger steps into the lamplight between us."
            "Steel rings once. Twice. The guard is fast. Much faster than a dormitory guard should be. Much faster than Felix. But Rudiger only has to hold him for a breath, and he does."
            ru "Go! Young master, GO!"
            "We run. The document crackles in my coat all the way up two hundred and twelve stairs. Behind us, the guard doesn't chase. He doesn't need to."
            "He's seen Rudiger's face."
            $ took_seal = True
            $ guard_saw = True
            $ rud += 1
    if c_chapter5_7 == 3:
        if not (withR):
            jump ending_silenced
        if withR:
            "We make the stairs with the guard's lantern swinging behind us. I leave the document behind on the desk."
            "At the top, Rudiger slams the wall shut and jams a bench against it."
            th "Coward. Again."
            $ took_seal = False
            $ fear += 1
    jump chapter5_after_ending_silenced

label ending_silenced:
    $ cue_music("bad ending theme, a single bell")
    "The guard's hand closes on my collar before I reach the third step."
    "He's fast. Much faster than a dormitory guard should be. He lifts me off the stairs one-handed, the way the cleaner lifted the wardrobe, and looks at me with mild, tired disappointment, as if I'm a dog that has got into the kitchen again."
    gu "Gullielmo. I told you. Nobody goes in or out after dark without me knowing."
    scene bg black with dissolve
    $ cue_sfx("a lock, clicking shut")
    "Three days later, at morning assembly, the Headmaster clears his throat."
    hm "Lord Tristan von Gullielmo has withdrawn from Hollustia, to his family's care. We wish him peace."
    hm "Let our Kingdom be Everlasting."
    "Students" "Let our Love for her be Immortal."
    "In the north, a carriage arrives at Gullielmo Manor with a sealed coffin and a letter about a fever."
    "Mother sets another place at breakfast."
    call ending_card("ENDING 3: SILENCED")
    $ unlock_ending("Silenced")
    return
label chapter5_after_ending_silenced:
    pass

label s5_5:
    $ location_card("Hollustia Academy, the alchemy hall and the library", "Morning")
    scene bg alchemy_hall_day with dissolve
    $ cue_music("aftermath, a solo cello")
    $ show_day("Day 50")
    "I don't sleep. I sit on the floor of my room with my back to the door until the first bell, holding everything I took against my chest."
    if took_seal:
        "The document, unopened. I can't make myself break the sun."
    if took_book:
        "Safrene's mother's book of names. Every one of them ticked."
    "At the second bell, I walk to the alchemy hall like any first-year on his way to a lecture."
    "The storeroom wall is fresh plaster. Still damp, still grey, smoothed flat. The iron ring is gone. The jar of bitterroot is back on its shelf. The arc of salt on the floor has been scrubbed away."
    "A cleaner in a grey smock is wiping down the shelves. He doesn't turn round."
    cl "Morning, young lord. Mind the step."
    if guard_saw:
        "At the dormitory gate, the guard is on duty as always. He nods to me. Then, very deliberately, he looks past me at Rudiger, and keeps looking until Rudiger looks away."
        th "He saw Rudiger's face."
        th "Everyone who helps me, dies."
    scene bg dining_hall_day with dissolve
    "I tell them at breakfast. Not everything. Enough."
    fr "{i}(staring){/i} A dungeon. Under the alchemy hall. With cages."
    fr "Tristan. You haven't slept in a week. I say this as your friend. You look like a man who's seen things in the bottom of a cider cup."
    nz "{i}(very quietly){/i} I believe you. I think. Young master, do you have anything? Anything at all?"
    if took_seal or took_book:
        "I touch my coat, over my heart. They see me do it."
        nz "{i}(going pale){/i} Don't show us here. Not here."
    else:
        tr "Nothing they'd believe."
    me "{i}(who hasn't said a word){/i} The sun. You said there was a seal with a sun on it."
    me "That's... Tristan, that isn't a seal you can buy. That's a royal seal. My father uses that wax. Only in one office. Only for one family."
    scene bg library_third_floor_day with dissolve
    $ cue_music("library theme, the piano bright and warm, horribly so")
    "Helios is in the window seat with a pot of tea and two cups."
    "He looks up, and his face lights the way it always does."
    he "Tristan! You look like you've seen a ghost."
    he "Sit. Sit, please. Whatever it is, it'll look smaller over tea."
    if told_helios_lab:
        he "{i}(leaning forward, eyes shining){/i} Well? You went, didn't you? Beneath the alchemy hall. I could tell the moment you came up the stairs."
        he "Tell me everything you found. Every single thing."
    menu:
        "Tell him about the cage and the seal":
            $ c_chapter5_8 = 1
            $ hel += 2
            $ told_helios_all = True
        "\"Bad dreams, that's all.\"":
            $ c_chapter5_8 = 2
            $ notice += 1
        "Tell him about Penelope, but not the seal":
            $ c_chapter5_8 = 3
            $ hel += 1
    if c_chapter5_8 == 1:
        "I tell him. The roots. The cages. The ledger. The thing in the deepest cage with my sister's face. The seal, a sun with rays."
        "He listens without moving, the way he always does. When I describe the face, his eyes fill, and a tear runs down his cheek, and he doesn't wipe it away."
        he "Oh, Tristan. Oh, I'm so sorry."
        he "A sun. That's... that's my family's seal. My father's. Tristan, if this goes to the palace... if my father knew about this..."
        "He takes my hand across the table. His fingers are very cold."
        he "Let me help. Please. Let me find out what my father knows. I'm his son. Nobody refuses me."
        th "He's crying for her. Real tears."
        th "For the first time since the festival, I don't feel alone."
    if c_chapter5_8 == 2:
        he "{i}(studying me for a long moment, then smiling){/i} Bad dreams. Of course."
        he "You'll tell me when you're ready. I'm very patient. I've had a great deal of practice."
    if c_chapter5_8 == 3:
        "I tell him about Penny. Only Penny. Not where. Not how I got there. Not the seal."
        he "{i}(very softly){/i} Then she's alive, in a way. After all this time."
        he "I don't know if that's a mercy or the cruellest thing I've ever heard. I'm so sorry, Tristan."
        th "He sounds as broken as I feel."
    if guard_saw:
        scene bg dorm_room_dawn with dissolve
        $ cue_music("none")
        $ show_day("Day 51")
        "Rudiger isn't in the side room when I wake. His bed hasn't been slept in. His sword is gone."
        "They find him at the second bell, at the bottom of the alchemy storeroom, in front of a fresh plaster wall. His neck is broken. There are stolen jars of ash-ore and bitterroot spilled around him, and binding salts on his hands."
        hm "{i}(in the doorway of my room, grey-faced, with two guards behind him){/i} Your servant was caught stealing alchemical reagents in the night, Lord Gullielmo. It appears he fell."
        hm "It also appears that he was not stealing for himself."
        th "He didn't fall. He went back. Alone. To make sure they'd blame him and not me. Or they took him, and made it look that way."
        th "He's seen Rudiger's face. Everyone who helps me, dies."
        "The guards search my room. They find the salts in my coat seams. They find my notes, in runes nobody can read, which looks exactly like an occultist's cipher."
        "Watch Captain" "Lord Tristan von Gullielmo, you will come with us."
        if lav >= 4 and laviene == "accepted":
            "I spend two days in a cell under the city watch-house, with my back against the wall, counting the stones. On the third morning, the door opens."
            lv "{i}(in the corridor, very pale, very straight){/i} My father wrote to the Headmaster and the Watch Commander. Personally. The Duke of Grahamfell vouches for you."
            lv "He wants to know why. So do I. You will tell me, Tristan. Not today. But you will."
            "I walk out into the light. The first thing I think is that I have to tell Rudiger."
            "The second thing I think is that I can't."
            $ rud_dead = True
            $ lav += 2
            $ grief += 3
        else:
            $ rud_dead = True
            jump ending_framed
    scene bg dorm_room_evening with dissolve
    $ cue_music("night theme")
    "That evening, back in my room, the plaster smell is still in my clothes."
    if penny_freed:
        th "She's gone. I did it. With my own hands, and Felix's flint, and Mother's lullaby."
        th "They'll know someone was down there. They'll move everything else. And they'll be looking for whoever lit the fire."
    else:
        th "They'll move her. Tonight, or tomorrow. They'll move everything. By the time I can prove anything, there'll be nothing under that hall but dead roots and fresh plaster."
    th "I should go back down. Tonight. Alone. Before it's too late."
    th "Or I should wait. Think. Write it all down. Find out whose sun it is before the sun finds me."
    menu:
        "Go back down tonight, alone":
            $ c_chapter5_9 = 1
        "Wait. Write everything down. Plan.":
            $ c_chapter5_9 = 2
    if c_chapter5_9 == 1:
        if penny_freed:
            "The deepest cage is ash. And the guard is waiting at the bottom of the stairs."
            jump ending_silenced
        else:
            jump ending_brother
    if c_chapter5_9 == 2:
        jump s5_6
    jump chapter5_after_ending_brother

label ending_brother:
    scene bg stair_descent with dissolve
    $ cue_music("the music-box lullaby, out of tune, louder with every step")
    "The plaster gives at a push, as if it wanted me to come back."
    "I don't count the steps this time. I don't need to. My feet remember."
    "At the bottom, the lamps are lit. The desks are bare. The jars are gone. The cages are empty and scrubbed and smell of soap."
    "All except the deepest one."
    "Its door stands open."
    $ cue_sfx("click")
    "Something waits in the dark between the roots, wearing my sister's face. It has stopped counting."
    "It has learned to shape one more sound."
    chm "{i}(wet, broken, almost a word){/i} Brrr... thhh... rrr."
    scene bg black with dissolve
    $ cue_sfx("click. Click. Click.")
    "Three days later, at morning assembly, the Headmaster clears his throat."
    "In the north, Mother sets another place at breakfast. Then another."
    call ending_card("ENDING: BROTHER")
    $ unlock_ending("Brother")
    return
label chapter5_after_ending_brother:
    pass

label s5_6:
    $ location_card("Hollustia Academy, Tristan's room", "Night")
    scene bg dorm_room_night with dissolve
    $ cue_music("Part 1 closing theme, Safrene's melody and the music box together")
    "I don't go back down."
    "It's the hardest thing I've ever not done."
    "Instead I take a clean notebook and write it all out, from the beginning, in forest-tribe runes. The forest road. Felix's monster that chose."
    "The Pale Curse that only takes the unguarded. The archive. The ages. The decree. The margins. The ribbon. The roots. The ledger. {i}Gullielmo, P. Northern road. Received.{/i}"
    if took_seal:
        "And at the end, the sun. I hold the document over the candle for a long time, then put it away still sealed. {i}Not yet. Not until I know whose hand pressed it.{/i}"
    if took_book:
        "I put Safrene's mother's book beside my notebook. Two lists of names. Hers, written in grief. Mine, written in runes."
    if rud_dead:
        "I look up at the doorway out of habit. It's empty. It will always be empty now."
        th "What do we do now, Rudiger? There's no we."
        tr "{i}(to the empty doorway){/i} Now I find out where the sun lives."
    else:
        ru "{i}(from the doorway){/i} You're writing, not running. Good."
        ru "What do we do now, young master?"
        tr "Now we find out where the sun lives."
    "I write one more letter before I sleep. To Mother. In the runes she never learned, because she'll take it to Felix, and Felix will read it to her by the fire."
    th "Mother. I've found Penny. Keep the brooch hidden. Tell Felix the monster was obeying someone, just like he said. I'm keeping my promise. I'm coming home. But not yet."
    scene bg forest_road_night with dissolve
    $ cue_music("the music-box lullaby, in tune for the first time")
    "That night, Penelope is waiting at the edge of the trees."
    "There's no blood on her face. Her hair is clean and silver in the moonlight. She's five years old, and she's holding the wooden owl that looks like a potato with opinions."
    "She isn't counting."
    if penny_freed:
        pe "Thank you, brother. It's warm now."
        pe "Now find her."
    else:
        pe "You found me, brother."
        pe "Now find her."
    "She turns and walks into the trees, and for the first time in ten years, I don't wake up screaming."
    scene bg black with dissolve
    call title_card("END OF PART ONE: THE ACADEMY")
    call title_card("PART TWO: THE CROWN")
    jump part1_end
