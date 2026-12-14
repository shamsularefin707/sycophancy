## Chapter 3 — generated from the script doc by tools/convert.py. Do not edit by hand;
## fix the script or tools/patches.py and re-run the converter.

label chapter3:
    call chapter_card("Chapter 3: The Empty Seat")

label s3_1:
    $ location_card("Hollustia Academy, the Great Hall", "Morning assembly")
    scene bg great_hall_day with dissolve
    $ cue_music("ceremonial organ, low and slow")
    $ show_day("Day 32")
    "The next morning there is an assembly. There is never an assembly on a weekday."
    "The Headmaster climbs to the lectern with a sheet of paper. He doesn't look at it. He doesn't need to."
    hm "Students. A short announcement."
    hm "Lady Safrene von Demetive has withdrawn from Hollustia, to her family's care. Her condition, as many of you know, was a delicate one. We wish her peace."
    "A murmur runs along the benches. Not shock. Something closer to relief, or the satisfaction of a bet coming in."
    hm "Let our Kingdom be Everlasting."
    "Students" "Let our Love for her be Immortal."
    th "Her family's care."
    th "Her family is a dead father, a dead mother, and a harbour that belongs to the crown. There is nobody left to care for her. She told me so herself, with her mother's book in her hands."
    th "She was going to tell me something after the festival. She said, \"when I'm sure\"."
    scene bg dining_hall_day with dissolve
    $ cue_sfx("hall noise, quieter than usual")
    "At breakfast, nobody sits in Safrene's empty seat. Somebody has put a salt cellar there, as though to mark it."
    nz "{i}(sliding in beside me, low){/i} They're saying it was Makerel. He threatened her in the courtyard, everyone heard. \"You'll regret this.\" And now she's gone."
    fr "{i}(through a mouthful of bread){/i} Leave it, Tristan. I mean it kindly. A girl with the curse goes home to die. It happens. It's sad. It's not a mystery."
    me "{i}(very quietly, not looking up){/i} It happens a lot, actually."
    tr "What do you mean, a lot?"
    me "Nothing. Sorry. Just... my father files the withdrawal notices for the palace. There are a lot of them. More than you'd think."
    th "Even my friends want me to look away. It would be so easy."
    th "Breakfast. Lectures. The easy life. All I have to do is nothing."
    menu:
        "\"She didn't go home. She had no home to go to.\"":
            $ c_chapter3_1 = 1
            $ courage += 1
            $ fri -= 1
        "\"Meriel. How many is a lot?\"":
            $ c_chapter3_1 = 2
            $ notice += 1
            $ mer += 1
        "Say nothing and finish breakfast":
            $ c_chapter3_1 = 3
            $ easy_life += 1
            $ fear += 1
    if c_chapter3_1 == 1:
        "The table goes quiet."
        fr "{i}(putting down his bread){/i} You really liked her."
        tr "I really believed her."
        fr "{i}(after a long moment){/i} That's worse, isn't it."
    if c_chapter3_1 == 2:
        me "{i}(barely moving her lips){/i} Dozens. Every year. From the preparatory schools, mostly, the little academies that ready children for Hollustia."
        me "Almost never from here. Always the same words. \"Withdrawn to the family's care.\" Father says it's a mercy, letting them die at home."
        me "Please don't make me say any more at breakfast."
    if c_chapter3_1 == 3:
        "I finish my bread. It tastes like the paper the Headmaster didn't read from."
    "A page in royal livery stops at our table and holds out a folded note sealed with a small silver leaf. Helios's private seal."
    "Helios (note)" "Tristan. I heard about Lady Demetive this morning. I'm so terribly sorry. I know you two had become friends. Come and find me in the window seat when you can. You shouldn't be alone with this. Yours, H."
    "His handwriting is beautiful and strangely old-fashioned: every long s drawn tall and looped, the way scribes wrote in the old portraits in the Great Hall."
    th "He heard this morning. The assembly was an hour ago."
    th "He's a prince. Princes hear things first. That's all it is."

label s3_2:
    $ location_card("Hollustia Academy, the west wing, Safrene's room", "Evening")
    scene bg west_wing_corridor_evening with dissolve
    $ cue_music("investigation theme, a ticking clock under low strings")
    $ show_day("Day 32, evening")
    "Boys are not allowed in the west wing. There is a matron at the stairs and a list on her desk, and the matron has the shoulders of a wrestler."
    th "I need another way in."
    menu:
        "Ask Meriel to bring you up as her \"cousin with a delivery\"":
            $ c_chapter3_2 = 1
            $ mer += 1
            $ notice += 1
        "Go up the servants' stair with Rudiger during the laundry hour":
            $ c_chapter3_2 = 2
            $ rud += 1
            $ courage += 1
        "Give up and go back to your room":
            $ c_chapter3_2 = 3
            $ easy_life += 2
    $ west_route = c_chapter3_2
    if c_chapter3_2 == 1:
        me "{i}(horrified){/i} You want me to lie to the matron?"
        tr "I want you to tell her a slightly inaccurate truth."
        me "That's what my father calls the whole records office."
        me "{i}(taking a deep breath){/i} Carry this basket. Look boring. You're very good at looking boring, Tristan. It's one of your best qualities."
        "The matron glances at the basket, at Meriel, at me. She waves us through without a word."
    if c_chapter3_2 == 2:
        ru "The servants' stair is unguarded between the seventh and eighth bells, while the linens go down. I asked a laundry maid."
        tr "You asked a laundry maid."
        ru "I asked her very politely. And carried her baskets for a week."
        "We go up the narrow back stairs with our arms full of sheets, two servants among a dozen. Nobody looks at servants. That's what Rudiger has always understood about the world, and I have always forgotten."
    if c_chapter3_2 == 3:
        th "It's not my business. It's a girls' dormitory. I'd be expelled."
        th "She said, \"Thank you for not looking away.\""
        "I go back to my room and look at the wall until the tenth bell."
        jump s3_3
    scene bg safrene_room_evening with dissolve
    $ cue_music("almost silent, the ticking clock")
    "The door isn't locked."
    "The room is too clean. Bare mattress, stripped to the ticking. Empty shelves. No books, though she had six open at once in the library every afternoon."
    "The wardrobe stands open and empty. Her trunk sits at the foot of the bed with its lid up and nothing inside it but a folded grey dress."
    "The whole room smells of soap. Strong soap. The kind used for scrubbing floors."
    th "Someone has already been here. Someone careful."
    $ inv_chapter3_3 = set()
    while len(inv_chapter3_3) < 3:
        menu:
            "Examine the windowsill" if "1" not in inv_chapter3_3:
                $ inv_chapter3_3.add("1")
                "The window faces east, over the gardens. In the corner of the sill, where the scrubbing brush didn't quite reach, there's a fine grey crust, like ash."
                "I crush a little between my fingers. It's sharp. Bitter. A smell like a lemon dropped into a forge."
                th "I know this smell. I made this, at the entrance exam. With my own hands. Binding salts."
                th "Why would there be binding salts on Safrene's windowsill? You only use them to stabilise something volatile. Something that would otherwise... come apart."
                "I lean out of the window. The wall below is sheer stone, two floors down to the garden."
                "And on the outside of the sill, cut deep into the stone, there are three long gouges. Parallel. Fresh. The width of a big man's fingers apart."
                "My shoulder burns."
                th "Three ridges. Shoulder to back. I know exactly what made these."
                $ clue("Safrene's windowsill: binding salts, the same grey crust I made at the exam. Outside the sill, three fresh claw gouges in the stone, like my scar.")
                th "No. No. That's insane. It's a monster forest in the north. This is the capital. This is the academy."
                $ fear += 1
                $ courage += 1
            "Search the desk" if "2" not in inv_chapter3_3:
                $ inv_chapter3_3.add("2")
                "The desk has been cleared, but not emptied. Whoever cleaned it left the rubbish behind: blotting paper, a broken nib, and a sheet of scrap covered in what looks like a child's scribbles."
                "Not scribbles. Runes. The forest-tribe runes the northern trappers use, the ones Felix taught me as a boy, the ones I showed Safrene in the library. She wrote this for me, in the only script in this academy nobody else could read."
                th "I am grateful to you, Tristan."
                th "Now I know why we were ruined."
                $ clue("Scrap on Safrene's desk, in northern forest-tribe runes: \"I am grateful to you, Tristan.\" \"Now I know why we were ruined.\" The runes break off mid-word.")
                "The cleaners must have looked straight at it and seen nonsense. A desk scrubbed too clean would have looked wrong, so they left the nonsense. After the second line, the runes break off mid-word, as if she was interrupted."
                if saf >= 5:
                    th "She wrote my name. In the middle of whatever she was working out, she stopped to write my name."
                    "I fold the page into my coat, against my chest, and for a moment I can't breathe for an entirely different reason."
            "Open the trunk" if "3" not in inv_chapter3_3:
                $ inv_chapter3_3.add("3")
                "The grey dress, folded. Underneath it, nothing. No letters. No keepsakes. No little leather notebook worn soft at the corners."
                th "Her mother's book. The names. She had it with her at the festival. She was holding it against her chest."
                $ clue("Safrene's trunk: her dresses were taken but one was left. Her mother's book of names is gone.")
                th "If she'd really gone home, she'd have taken her dresses and left the book? No. She'd have left the dresses and taken the book. And someone's taken the book and left the dress."
            "Ask the cleaner in the corridor" if "4" not in inv_chapter3_3:
                $ inv_chapter3_3.add("4")
                "The cleaner in the grey smock is mopping the corridor outside, slow, even strokes. The same one who carried the wardrobe."
                cl "{i}(not stopping his mop){/i} You're in the wrong wing, young lord."
                tr "I'm looking for something Lady Demetive borrowed."
                cl "Nothing left in there to borrow. Mind the step on your way out."
                "He doesn't ask my name. He doesn't need to. He looks at my face the way the gate guard looks at the doors, as if he's filing it somewhere."
                if west_route == 1:
                    me "{i}(later, on the stairs, whispering){/i} They were in her room before the first bell. I heard the buckets. Before anyone knew she was gone."
                if west_route == 2:
                    ru "{i}(later, on the servants' stair){/i} The laundry maid says the cleaners stripped that bed before the first bell. Before the assembly. Before anyone knew."
                $ clue("Safrene's room was scrubbed before the first bell, before her withdrawal was announced. The cleaner saw me in the west wing.")
                th "They emptied her room before anyone announced she was gone."
                $ notice += 1
                $ susp += 1
            "Leave the room" if "5" not in inv_chapter3_3:
                $ inv_chapter3_3.add("5")
                $ inv_chapter3_3.update([str(k) for k in range(1, 20)])
                "I take one last look at the bare room, the folded dress, the scrubbed floor."
                th "Safrene. Where did they take you?"
    "footsteps on the stairs, and the matron's keys. Whatever I haven't seen, I won't see tonight."

label s3_3:
    $ location_card("Hollustia Academy, the dormitory corridor", "Night")
    scene bg dorm_corridor_night with dissolve
    $ cue_music("Laviene's theme, a harpsichord, tense")
    $ show_day("Day 32, night")
    "I'm almost back to the east wing when someone steps out of the shadow of the stairwell."
    lv "Tristan. I've been looking for you."
    "She's still in her day clothes, a shawl around her shoulders. She must have been waiting a long time."
    lv "You were in the west wing. Don't bother denying it. Half the girls on the second floor saw you go up."
    tr "I wasn't going to deny it."
    lv "You're asking questions about the Demetive girl. People are noticing. The matron noticed. The prefects noticed. Do you understand what that means?"
    lv "Honestly. She was a fallen noble with the Pale Curse. Two years past when she should have gone. Girls like that disappear. Everyone in this academy knew it was coming except you."
    lv "She probably knew it too. That's why she clung to you. A drowning girl grabs the nearest rope."
    th "Clung to me. She never once clung to anyone."
    if lav >= 3:
        lv "{i}(more quietly){/i} I'm not saying it to hurt you. I'm saying it because I've watched you for a month, and you look worse every day. You're not sleeping. You're not eating. You're turning into a ghost over a girl you met at a festival."
    lv "Stop this. Stop it now, for your own sake. Whatever you think you'll find, you won't. And whatever you find, you'll wish you hadn't."
    th "That's almost exactly what the Diplomacy professor said. Some wounds are better left closed."
    menu:
        "\"You're worried about me. Then help me, instead of stopping me.\"":
            $ c_chapter3_4 = 1
            $ laviene = "accepted"
            $ lav += 2
            $ courage += 1
        "\"This doesn't concern you, Laviene.\"":
            $ c_chapter3_4 = 2
            $ laviene = "avoided"
            $ lav -= 2
        "\"You're right. I'll stop.\" (a lie)":
            $ c_chapter3_4 = 3
            $ laviene = "deceived"
            $ lav += 1
            $ selfishness += 1
    if c_chapter3_4 == 1:
        "She stares at me as if I've asked her to help me rob a bank."
        lv "Help you. With her."
        tr "With finding out what happened to her. You hear everything in this academy, Laviene. More than Meriel. More than Nozel. You always have."
        lv "{i}(a long silence){/i} Fine."
        lv "I'll keep my ears open. I'll tell you what I hear. But if this starts to hurt you, Tristan, I'm stopping it myself. With my father's help if I have to."
        th "She agreed too quickly. Or too slowly. I can't tell which."
        th "I can't tell if she's helping me find Safrene, or helping herself keep me."
    if c_chapter3_4 == 2:
        lv "Doesn't concern me."
        "For a moment she looks as if I've slapped her. Then her face closes like a door."
        lv "Then don't come to me when it all falls on your head. Because it will, Tristan. It always does, for people who won't listen."
        "She walks away down the corridor without looking back. Her shawl slips off one shoulder, and she doesn't fix it."
    if c_chapter3_4 == 3:
        lv "{i}(relief, so much of it that it surprises me){/i} Good. Good. Thank you."
        "She takes my hand for a moment, which she has never done, not even at the winter balls."
        lv "You'll see. In a month, you won't even remember her name."
        th "I'll remember it. I'll remember it every day."
        th "And now I've lied to the only person who's been honest with me about how much she cares."
    $ clue("Laviene: \"Whatever you think you'll find, you won't. And whatever you find, you'll wish you hadn't.\" The same thing the Diplomacy professor said.")

label s3_4:
    $ location_card("Hollustia Academy, the library window seat", "The next afternoon")
    scene bg library_third_floor_day with dissolve
    $ cue_music("library theme, the piano slower than before")
    $ show_day("Day 33")
    "Helios is in the window seat, as always. When he sees me coming up the stairs he puts down his book and stands up, which he has never done before."
    he "Tristan."
    "He doesn't say anything else. He just puts a hand on my shoulder, the left one, very gently, right over the scar. As if he knows exactly where it is."
    he "Sit. Please. You look like you've been awake since the festival."
    tr "I have."
    "We sit. Below us, the library is full of students pretending to study. Up here it's quiet, and the window that doesn't close lets in a cold, clean draught."
    he "I'm so sorry. I know she mattered to you."
    if danced == "safrene":
        he "I saw you dance with her."
    if danced == "laviene":
        he "Well. I saw you look at her while you danced with someone else. That's almost the same thing."
    he "Do you want to talk about it? Or shall I talk about something else, very loudly, so you don't have to?"
    menu:
        "Tell him everything you found in her room":
            $ c_chapter3_5 = 1
            $ hel += 2
            $ told_helios = True
        "Tell him she didn't go home, but nothing more":
            $ c_chapter3_5 = 2
            $ hel += 1
            $ notice += 1
        "\"Talk about something else. Please.\"":
            $ c_chapter3_5 = 3
            $ easy_life += 1
    if c_chapter3_5 == 1:
        "I tell him. The scrubbed floor. The missing book. The torn page. The binding salts on the sill."
        "And the three gouges in the stone outside her window."
        "Helios listens the way he always does, perfectly still, eyes on my face. When I describe the gouges, something moves behind his eyes, very quickly, like a fish turning in deep water. Then it's gone."
        he "Three marks. Like your shoulder."
        tr "Exactly like my shoulder."
        he "{i}(softly){/i} Tristan. That's... that's terrifying. You're sure?"
        tr "I'm sure."
        he "Then you need to be very careful. If something like that is inside the academy walls, it isn't here by accident."
        "He's quiet for a moment."
        he "Have you thought about the Vashford boy? Makerel. He threatened her in front of the whole courtyard. And the Empire has always had... stranger things in its forests than we do. My father's ministers say so, anyway."
        th "Makerel. A Vashford beast in the capital. It would make sense. It would make everything make sense."
        if trust <= 1:
            th "So why does it feel like being handed an answer?"
        else:
            th "Makerel. Of course. It must be him."
    if c_chapter3_5 == 2:
        tr "She didn't go home, Helios. She had no home to go to. Her room was scrubbed before the assembly even started."
        he "{i}(frowning){/i} Before? You're certain?"
        tr "Someone in the west wing heard them scrubbing before the first bell."
        he "That's strange. That's very strange."
        he "You know who else was strange with her? The Vashford boy. Makerel. You were there. \"You'll regret this.\" People don't say that unless they mean to make it true."
        th "Everyone keeps saying Makerel. Nozel. The whole dining hall. And now Helios."
    if c_chapter3_5 == 3:
        he "{i}(gently){/i} Of course."
        "And he does. He talks about the history of the window that doesn't close, which, he says, has been broken for two hundred years because a dean once stuck his head out of it to shout at a student and got stuck."
        "He talks about the wine of Fenolia and the salt of Lunaris and the bears of the north. He talks until the light goes amber."
        "It helps. It helps more than I want it to."
        "As I'm leaving, he says, almost as an afterthought:"
        he "If you do want to know what happened to her, I'd start with Makerel. I'm only saying. He's the one who promised she'd regret it."
    he "And Tristan. If you need anything, anything at all, from the palace, from my father's people, you ask me. I mean it. I've never had a friend before. I'd like to be good at it."
    menu:
        "\"Thank you. I might.\"":
            $ c_chapter3_6 = 1
            $ hel += 1
            $ trust += 1
            $ helios_help = True
        "\"I'll manage on my own.\"":
            $ c_chapter3_6 = 2
            $ hel -= 1
            $ notice += 1
    if c_chapter3_6 == 1:
        he "{i}(beaming){/i} Good. Good. I'll start asking quietly. Princes are very good at asking quietly. Nobody ever refuses us."
    if c_chapter3_6 == 2:
        he "{i}(a little hurt, hiding it well){/i} Of course. You're from the north. You manage everything on your own. I'll be here anyway, if you change your mind."
    $ clue("Helios suggested Ester de Makerel, unprompted. \"He's the one who promised she'd regret it.\"")
    "On the way down the stairs, I pass the front desk. The old librarian is squinting at the empty space beside his elbow where the tea usually sits."
    li "Northern boy. Still no tea. Still no Lady Demetive."
    li "Forty years I've worked here. You know how many of students like her have \"withdrawn\"?"
    tr "How many?"
    li "{i}(tapping the side of his nose, very slowly){/i} Come back when the library's closed, and I'll tell you. Not now. Too many ears."

label s3_5:
    $ location_card("Hollustia Academy, the Headmaster's inquiry room", "Afternoon")
    scene bg inquiry_room_day with dissolve
    $ cue_music("courtroom theme, slow drum and low brass")
    $ show_day("Day 35")
    "Two days later, a guard finds Safrene's hair ribbon in Ester de Makerel's locker."
    "By noon the whole academy knows. By the second afternoon bell, the Headmaster has called an inquiry, and because I was \"seen with the girl\", I'm called too."
    "The inquiry room is small, panelled in dark wood, with a long table at one end. The Headmaster sits in the middle. The Professor of Diplomacy sits at his right hand, hands folded. At his left, a clerk with a quill."
    "Ester stands in front of the table. He is very straight, and very pale, and for the first time since he arrived he doesn't look like he's pricing the room."
    if laviene == "accepted":
        "Just before I go in, Laviene presses past me in the doorway and slips a folded note into my hand without looking at me."
        th "The guard went to Makerel's locker an hour before anyone told him to search it. My maid saw. L."
        $ lav += 1
        $ notice += 1
        $ clue("Laviene's note: the guard went to Ester's locker an hour before anyone ordered a search.")
    if laviene == "avoided":
        "Laviene is already in the room, sitting on the bench along the wall. When the Headmaster asks who saw Lord Gullielmo in the west wing on the night after the withdrawal, she raises her hand without looking at me."
        lv "I did, Headmaster. On the stairs. Shortly before the tenth bell."
        hm "A boy in the west wing after dark, Lord Gullielmo. We will discuss your discipline when this matter is settled. Until then, you are confined to the east wing after the eighth bell."
        $ notice += 2
        $ susp += 1
        $ confined = True
    hm "Lord Makerel. A ribbon belonging to Lady Demetive was found folded at the back of your locker. Explain it."
    es "I can't. I never touched her. I never touched her ribbon. I was in the duelling hall the whole night of the festival."
    hm "You threatened her in the courtyard. Before witnesses."
    es "I was angry. I'm from Vashford. We say things when we're angry. We don't steal girls."
    pd "{i}(mildly){/i} Vashford has been known to take a great many things that aren't theirs, Lord Makerel. Provinces. Rivers. Daughters, on occasion."
    "Ester's jaw tightens. He says nothing."
    "The Headmaster turns to the guard standing by the door. The same broad, quiet guard from the dormitory gate."
    hm "You found it?"
    gu "Found it myself, Headmaster. Folded neat at the back of his locker, under his riding gloves."
    $ clue("The guard who \"found\" the ribbon was on duty at the dormitory gate on festival night.")
    th "That guard. The one at the dormitory gate on festival night. The one who stepped between me and Safrene and said, \"I'll see her to the door. That's my duty.\""
    "The ribbon lies on the table in front of the Headmaster. Pale blue silk."
    "I look at it for a long moment."
    "It's been pressed flat. Perfectly flat, like it's been ironed. And it's bone dry, and clean, and bright."
    th "It rained that night. It rained from midnight until dawn. She walked back through it. I watched the ribbon go dark and wet against her hair."
    th "Silk that's been soaked and left folded in a locker for four days doesn't look like that. It puckers. It stains. It smells."
    $ clue("The ribbon in Ester's locker is dry, pressed and clean, though Safrene wore it in the rain that night.")
    th "Someone dried it. Someone pressed it. Someone put it there afterwards."
    $ clue("Fredrich: Ester spent festival night in the duelling hall, losing to him until dawn.")
    fr "{i}(from the witness bench, under his breath, to me){/i} He's not lying about the duelling hall. He lost to me until dawn. Badly. Eleven bouts. I've got the bruises to prove it."
    hm "Lord Gullielmo. You were seen with the girl more than anyone. Have you anything to add?"
    th "Think. What does the ribbon really tell me?"
    th "And what happens to whoever I point at?"
    $ deduction_banner()
    menu:
        "\"Ester took her. The ribbon proves it.\"":
            $ c_chapter3_7 = 1
            $ ester = "framed"
            $ trust += 1
            $ selfishness += 1
            $ ester_pick = 1
        "\"The ribbon was planted after the rain, and Ester has an alibi.\"":
            $ c_chapter3_7 = 2
            $ ester = "saved"
            $ ester_pick = 2
            $ courage += 1
            $ notice += 1
            $ trust -= 1
        "\"The old porter who keeps the locker keys must have put it there.\"":
            $ c_chapter3_7 = 3
            $ ester = "framed"
            $ wrong += 1
            $ fear += 1
            $ ester_pick = 3
    if c_chapter3_7 == 1:
        tr "It was in his locker. He threatened her in front of everyone. He said she'd regret it."
        hm "Thank you, Lord Gullielmo. The kingdom values honesty."
        "Ester turns and looks at me. Not with anger. With something worse: understanding."
        es "You don't believe that. I can see you don't. You're just glad it's me and not someone you'd have to be afraid of."
        pd "{i}(gently){/i} That will do, Lord Makerel."
        jump s3_6
    if c_chapter3_7 == 2:
        tr "That ribbon has never been rained on, Headmaster. Look at it. Lady Demetive wore it the night of the festival, and it poured from midnight to dawn. I saw it soaked through."
        tr "Silk doesn't come out of a downpour and a locker looking like that. Someone dried it. Pressed it. Placed it later."
        if laviene == "accepted":
            tr "And I'm told the guard went to Lord Makerel's locker an hour before anyone ordered a search."
            "The guard doesn't move. Not a muscle. But the Professor of Diplomacy turns his head and looks at him, just once, very briefly."
        tr "And Lord Eston will swear Lord Makerel spent the whole night losing duels."
        fr "{i}(standing){/i} Every single one, Headmaster. He's terrible. He drops his guard every time he gets angry, and he was very angry."
        "A few people laugh. The Headmaster doesn't."
        hm "{i}(after a long silence){/i} The inquiry will take that under advisement. Lord Makerel may return to his studies, pending further review."
        pd "{i}(to me, as we file out, almost too quietly to hear){/i} Remarkable eyes, Lord Gullielmo. A pity to waste them on ribbons."
        $ prof -= 1
        jump s3_6
    if c_chapter3_7 == 3:
        tr "The old porter. He keeps the keys to every locker in the east wing. Nobody else could have opened it without breaking the lock."
        hm "{i}(frowning){/i} The porter? He has served this academy for thirty years."
        hm "Very well. He will be questioned."
        jump s3_6

label s3_6:
    $ location_card("Hollustia Academy, corridors and courtyard", "The following days")
    scene bg corridor_evening with dissolve
    $ cue_music("aftermath, a solo cello")
    $ show_day("Day 36 to Day 38")
    if ester == "saved":
        "Ester finds me in the corridor outside the inquiry room. He waits until the others are gone."
        es "I don't owe you thanks, Gullielmo."
        tr "No."
        es "{i}(a long pause){/i} But Vashford remembers its debts. We're a cold people. We have long memories to stay warm."
        "He looks up and down the corridor, then steps closer."
        es "Your Demetive girl. Before the festival, before the courtyard, she came to me once. Alone. Not about dancing."
        es "She asked whether the banks of Vashford ever used a sun for a seal. A sun with rays."
        tr "What did you tell her?"
        es "The truth. No bank anywhere would dare. In Vashford our emperors seal with a wolf. A sun with rays belongs to one family in the whole world, and it isn't a family of bankers."
        es "Your royal house, Gullielmo. Nobody else may so much as paint it on a sign."
        th "A sun. The seal on the loans that ruined the Demetive family was a sun."
        th "The royal house."
        es "I don't know what she was looking for. But I know what she found frightened her. She thanked me as if I'd told her someone had died."
        $ clue("Ester: Safrene asked him whether any bank used a sun with rays for a seal. In Vashford and Aionia alike, the sun belongs to the royal house.")
        es "If you ever need to leave this kingdom in a hurry, Gullielmo, write to the house of Makerel. I'll remember your face. That was a threat once. Now it isn't."
        $ ester_debt = True
    if ester_pick == 1:
        "Ester is gone within the week. A carriage in Vashford grey waits at the main gate one morning, and he climbs into it without looking back. The other imperial students watch him go in silence."
        "At the last moment, he looks up at the east wing windows. At mine."
        "He doesn't wave. He doesn't shout. He just looks, the way you'd look at a face you mean to remember."
        th "It was easy. Pointing at him was the easiest thing I've done since I got here."
        th "That's what frightens me."
        $ selfishness += 1
    if ester_pick == 3:
        "The next morning, the old porter is found hanged in the porters' lodge."
        "There's a confession in his pocket, in handwriting nobody recognises. {i}I took the girl. I hid the ribbon. Forgive me.{/i} The porter, it turns out, could neither read nor write."
        "Ester is sent home anyway, \"for the peace of both nations\". And people start looking at me the way they looked at Safrene."
        nz "{i}(quietly, at supper){/i} Young master. They're saying you pointed at the porter to save the Vashford boy. They're saying you've got a taste for it."
        fr "{i}(not looking at me){/i} He was kind, the porter. He used to save the burnt bread for the stable cats."
        th "I pointed, and a man died. And it changed nothing."
        th "Someone wrote that confession. Someone who knew I'd point somewhere, and was waiting to see where."
        $ fri -= 1
        $ noz -= 1
    scene bg dorm_gate_evening with dissolve
    "That evening, the dormitory guard is back at his post at the gate. He nods to me as I pass, exactly as he nodded to Safrene."
    gu "Evening, Gullielmo. Curfew at the tenth bell."
    gu "Nobody goes in or out after dark without me knowing."

label s3_7:
    $ location_card("Hollustia Academy, Tristan's room", "Night")
    scene bg dorm_room_night with dissolve
    $ cue_music("night theme, very quiet")
    $ show_day("Day 38")
    "I spread everything on the floor. Every scrap from my notebook. Every clue, every line, every name."
    "Rudiger sits on the end of my bed and watches me do it."
    ru "Young master. You haven't slept in three days."
    tr "I'm thinking."
    ru "You're always thinking. This is different. This is the face you made when you were six, the week after the forest. You didn't speak for nine days. You just drew the same tree over and over."
    th "I don't remember that."
    th "I don't want to remember that."
    menu:
        "Tell Rudiger everything":
            $ c_chapter3_8 = 1
            $ rud += 2
            $ courage += 1
        "\"Go to bed, Rudiger.\"":
            $ c_chapter3_8 = 2
            $ rud -= 1
            $ insomnia += 1
    if c_chapter3_8 == 1:
        "I tell him. The binding salts. The gouges. The cleaner who scrubbed the room before breakfast. The guard. The ribbon. The professor who knew about the carriage."
        "He listens to all of it without interrupting. Then he gets up, takes my notebook, and sits down on the floor beside me."
        ru "{i}(with a smug look){/i} Then we'll need a second pair of eyes. Mine are cheaper than a prince's."
    if c_chapter3_8 == 2:
        ru "{i}(standing, slowly){/i} As you say. But I'm leaving the door open."
        "He leaves it open. I'm grateful for that more than I'll ever tell him."
    th "Children with grey-white hair. Vanishing. Every year, in every county."
    th "A Pale Curse that kills them by fourteen. Except the ones who are guarded. Except Safrene, until the day her guards stopped at the gate."
    th "Binding salts on her windowsill. Three claw marks in the stone. Like my shoulder. Like the forest road."
    th "A cleaner who scrubs a room before anyone's gone. A guard who finds a ribbon an hour before he's told to look."
    th "And a sun on the seal of the loans that ruined her family."
    th "It isn't a curse. It was never a curse."
    th "Someone is taking them. Someone has been taking them for a very long time."
    th "And the librarian said, \"Come back when the library's closed.\""
    scene bg forest_road_night at desaturate with dissolve
    $ cue_music("the music-box lullaby, out of tune")
    "That night, Penelope is waiting at the edge of the trees."
    "She doesn't count this time. She doesn't speak. She just lifts one small hand and points."
    "Not toward the south. Not toward the capital."
    "Down. At the ground beneath her bare feet."
    if courage >= 4:
        th "I'm coming, Penny. I'm coming."
    if fear >= 4:
        th "I can't. I can't, Penny. I'm sorry. I can't."
    scene bg dorm_room_night with dissolve
    "I wake with my hand on my shoulder and my heartbeat in my ears."
    "Across the grounds, a light is burning in the alchemy hall again. And for the first time, I notice it's not in the windows."
    "It's coming up through the grate in the floor of the yard outside it."
    call chapter_end("End of Chapter 3")
    jump chapter4
