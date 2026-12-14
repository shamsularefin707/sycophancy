## Chapter 4 — generated from the script doc by tools/convert.py. Do not edit by hand;
## fix the script or tools/patches.py and re-run the converter.

label chapter4:
    call chapter_card("Chapter 4: Records That Don't Exist")

label s4_1:
    $ location_card("Hollustia Academy, the library archive", "Night")
    scene bg library_night with dissolve
    $ cue_music("archive theme, a music box slowed almost to stopping, dripping water")
    $ show_day("Day 39")
    "The library closes at the ninth bell. At a quarter past, I knock on the side door the way the librarian told me to: twice, then once, then twice."
    "He opens it with a candle in one hand and his huge magnifying glass in the other, like a little old wizard from a children's book."
    li "Northern boy. You came. I half hoped you wouldn't."
    tr "You said you'd tell me how many students like her withdrew."
    li "I said I'd show you. Telling's for priests. Come."
    "He leads me through the dark stacks to a cupboard behind the history shelves. Most students think it's for mops. He takes a ring of iron keys from his belt, finds the right one by feel, and opens it."
    "Behind it, there are stairs. Narrow and steep, going down."
    scene bg archive_night with dissolve
    $ cue_sfx("footsteps on stone, a heavy door")
    "The archive lies beneath the library: a long, low room of stone, lined from floor to ceiling with wooden drawers. Hundreds of them. Each one has a little brass frame on the front holding a card, and each card has a year written on it in faded ink."
    "The air is cold and dry and smells of paper that hasn't been touched in a lifetime."
    li "Every student who ever walked into Hollustia has a file down here. Admission. Marks. Discipline. Departure."
    li "Nobody comes down here anymore. Nobody's asked for a withdrawal record in forty years."
    "He pulls open the drawer marked with this year and walks his fingers along the files until he finds one."
    li "Lady Demetive's."
    "He lays it open on a reading stand and holds the candle close. His hands are shaking."
    "The file is thin. Admission: first place of all candidates. Marks: first in History, first in Geography, first in Law. Discipline: none."
    "And on the last page, a form written out in a clerk's neat copying hand. {i}Notice of Withdrawal. The student named herein has withdrawn from Hollustia Academy to the care of her family.{/i}"
    "Signed by the Headmaster. Stamped with the academy seal."
    "Dated."
    th "The twenty-ninth day of term."
    th "The festival was the thirtieth."
    th "They signed her withdrawal the day before she vanished."
    th "Or a clerk filled in the papers ahead of time, because they always come in, and nobody ever checks the date on a girl like her. A lazy hand, not a guilty one."
    $ clue("Safrene's withdrawal form is signed and dated the day before the festival. Before she disappeared.")
    th "But a lazy hand only fills in papers early when he already knows they'll be needed."
    li "{i}(quietly){/i} Yes. I saw that too. I've been staring at it for three nights."
    li "Now. Look at this."
    "He goes along the wall, pulling drawers. One every five years or so. Ten years ago. Fifteen. Thirty. Forty-five. Sixty. He pulls out a withdrawal notice from each one and lays them side by side under the candle."
    "The same form, in the same clerk's hand. The same words. {i}Withdrawn to the care of her family.{/i}"
    "And in the margin of each one, in a small neat hand that isn't the Headmaster's, a single note."
    th "Pale complexion."
    th "Pale."
    th "Pale lineage. Confirmed."
    th "Pale."
    li "And look at the ages, boy. Fourteen. Fourteen and a half. Fifteen. Never older. Not once."
    li "Back then Hollustia took students at fourteen. Ten years ago, the entry age was raised to sixteen by royal decree. Since then, not one pale-haired student has reached this academy."
    li "Until her."
    $ clue("The withdrawn pale-haired students were all fourteen or fifteen. Ten years ago a royal decree raised Hollustia's entry age to sixteen. Safrene was the first pale-haired student to reach the academy since.")
    th "Raised to sixteen. As if someone knew they'd never live that long. Or made very sure of it."
    li "Forty years I've worked here. Twenty-three students like her, in the thirty years before the decree. Girls and boys. Every one of them fourteen or fifteen, and every one with that hair."
    li "I told myself it was the curse. That they went home to die. That was the kind way to see it."
    li "But the curse doesn't sign your withdrawal the day before you go, northern boy."
    "He pulls one last drawer, from the very bottom of the oldest wall, sixty-one years back. The paper is brown and brittle. Pinned to the top of the withdrawal notice is a little embossed card, the kind noble families use as calling cards."
    "A gull, flying over a wave."
    li "The Demetive crest. It turns up in the oldest drawers again and again. Cousins, second cousins, branch families. That bloodline has been \"withdrawing\" from this academy for longer than I've been alive."
    li "Never under the Demetive name, mind. Under the names of the little houses their daughters married into. Nobody counts little houses. And the curse explains everything, doesn't it? Nobody riots over a curse."
    li "The main house kept its head down on the coast and buried its dead quietly. Until eight years ago, when it stopped being a house at all."
    th "A gull over a wave."
    th "Mother's sewing box. The little enamel brooch she kept in the bottom tray, the one she said came with Penny the night she brought her home. I used to play with it."
    th "A gull, flying over a wave."
    "My hand goes to my shoulder. My breath goes short."
    menu:
        "Say nothing about the brooch, yet":
            $ c_chapter4_1 = 1
            $ fear += 1
        "\"My sister... I think my sister had this crest.\"":
            $ c_chapter4_1 = 2
            $ courage += 1
            $ notice += 1
    if c_chapter4_1 == 1:
        "I keep it inside. I fold it up very small and put it somewhere I can't feel it. For now."
        th "Later. When I'm sure. That's what she said too."
    if c_chapter4_1 == 2:
        li "{i}(lowering the candle, very slowly){/i} Your sister. The one with the hair."
        tr "My mother had a brooch. It came with her, the night she was brought to us. A gull over a wave."
        li "Then I'm very sorry, young lord. Because I don't think your sister was ever going to live to see this academy."
    $ clue("The archive: sixty years of grey-haired students \"withdrawn to the care of their family\". The margins say \"pale\", \"pale lineage, confirmed\". The Demetive crest, a gull over a wave, again and again.")
    $ clue("Mother kept an enamel brooch that came with Penelope the night she was brought home. A gull over a wave.")
    th "This isn't a curse. This is a harvest."
    li "I can find more. The older wall goes back two hundred years before it stops making sense. Give me a few nights."
    menu:
        "\"Meet only at night. Nothing written down leaves this room. Burn every copy.\"":
            $ c_chapter4_2 = 1
            $ careful = True
        "\"Copy everything you can find and bring it to me tomorrow.\"":
            $ c_chapter4_2 = 2
            $ susp += 1
            $ archive_help = "copies"
        "\"I'll bring friends to help you search.\"":
            $ c_chapter4_2 = 3
            $ susp += 1
            $ fri += 1
            $ archive_help = "friends"
    if c_chapter4_2 == 1:
        tr "Only at night. Only you and me. If anyone asks, I come for history texts."
        li "{i}(a dry chuckle){/i} You sound like a man who's been hunted before."
        tr "Only in dreams."
        li "Those are the hunters that teach you best."
    if c_chapter4_2 == 2:
        li "By tomorrow? My hands aren't what they were. My eyes are worse. But for her... yes. For her I'll try."
        "The next afternoon, he hands me a thick bundle of copies, openly, across the front desk, in front of three prefects and a cleaner in a grey smock."
        th "I didn't think. I didn't think about who'd be watching."
    if c_chapter4_2 == 3:
        li "Friends. You have friends who'll come down into the dark for a girl nobody liked?"
        tr "I hope so."
        li "{i}(softening){/i} Then you're richer than most dukes. Bring them. But quietly, boy. Quietly."

label s4_2:
    $ location_card("Hollustia Academy, the library archive, then the cloister", "Nights")
    scene bg archive_night with dissolve
    $ show_day("Day 40 to Day 42")
    if careful:
        "Three nights in a row, I slip in at a quarter past nine. Twice, then once, then twice."
        "The librarian reads me the margins in his creaking voice, the glass pressed so close to the paper his nose almost touches it. I memorise."
        "I don't write anything down until I'm back in my room with the shutters closed, and then I write it in a cipher Felix taught me when I was eight, for passing notes during sermons."
        "On the third night, he finds something different."
        li "This isn't a withdrawal. This is a requisition."
        li "For the alchemy masters. Eighty years ago. Ash-ore, bitterroot, acid. In quantities to make binding salts for an army. Signed and approved, with a note: {i}for the lower works.{/i}"
        tr "The lower works?"
        $ clue("An eighty-year-old requisition for huge quantities of binding salt ingredients, \"for the lower works\". There are no lower works on any plan.")
        li "{i}(squinting){/i} There are no lower works. Not in any plan of the academy I've ever seen."
    if archive_help == "friends":
        fr "{i}(holding a candle, whispering loudly){/i} Tristan, this is madness. You're digging through dead files for a girl who went home."
        nz "But if he's right, Fredrich? If it were your sister? You have four. Pick one."
        fr "{i}(after a long silence){/i} ...Fine. One night. Then I'm going back to hitting things, where I'm useful."
        "It isn't one night. It's three. Fredrich reads the old Law files. Nozel reads the ledgers, his merchant's eyes flying down columns of numbers faster than any of us."
        nz "Young master. Look. Every year a pale-haired student withdraws, the academy's alchemy budget goes up. A little. Then it comes back down. Like someone's paying for something, once a year."
        $ clue("Nozel: every year a pale-haired student withdraws, the alchemy budget rises, then falls. \"A delivery charge.\"")
        nz "In my father's business, we call that a delivery charge."
        "But three students and an old librarian carrying lamps into a forbidden archive three nights running are not quiet. And they are not subtle."
        $ fri += 1
        $ noz += 1
    if archive_help == "copies":
        "I read the copies in my room with the door locked. They're mostly withdrawal notices and margin notes. It's enough to see the pattern. It isn't enough to see anything else."
        "On the second night, I wake to find my door unlocked. Nothing in the room has been moved."
        "Except the bundle of copies, which is now neatly squared, its edges perfectly aligned, the way I never, ever leave anything."
        $ fear += 1
    scene bg cloister_evening with dissolve
    $ cue_music("quiet, the fountain")
    "On the third evening, Meriel finds me in the cloister. She looks like she hasn't slept either."
    me "Tristan. I wrote to my father. I asked him about withdrawal notices. Only... in a general way. Like an essay question."
    me "He wrote back the same day. That's never happened. He always takes a week."
    "She holds out the letter. Three lines, in a careful clerk's hand."
    th "My dear girl. Your studies should concern the kingdom's future, not its records. Please do not ask me about this again, in any letter, for any reason. Burn this. Your loving father."
    me "He's frightened. My father's never frightened. He copies death notices all day and eats his lunch at the same desk."
    menu:
        "\"Burn it, like he said. Don't ask him anything else.\"":
            $ c_chapter4_3 = 1
            $ mer += 1
            $ mer_safe = True
        "\"Could you find out more, if you went home on leave?\"":
            $ c_chapter4_3 = 2
            $ mer += 1
            $ susp += 1
            $ mer_safe = False
    if c_chapter4_3 == 1:
        me "{i}(relieved, and a little ashamed of it){/i} Thank you. I'll burn it tonight."
        me "But if you ever need the palace, Tristan. Really need it. I can get you in. Clerk's daughters run errands all over the palace. Everyone sees us. Nobody wonders why we're there."
    if c_chapter4_3 == 2:
        me "{i}(very pale){/i} I... could try. At midwinter. If I'm very careful."
        me "You'll owe me a pie. A big one."
        th "I'm putting her in danger. I know I'm putting her in danger."
    if hel >= 4 and helios_help:
        scene bg library_third_floor_day with dissolve
        "Helios is waiting in the window seat with a folded paper and a look of quiet triumph."
        he "I asked quietly, like I promised. My father's chancery keeps lists of everyone who crosses the northern border. Look."
        "He unfolds it. A list of Vashford merchants, couriers and diplomats who entered Aionia this year. Halfway down, underlined in red: {i}Household of the Duke of Makerel. Three carriages. Cargo: \"personal effects\". Not inspected.{/i}"
        he "Not inspected, Tristan. Three carriages. You could fit anyone in three carriages."
        menu:
            "Take the list and thank him":
                $ c_chapter4_4 = 1
                $ hel += 1
                $ trust += 1
                $ helios_list = True
            "\"Ester was cleared. I don't think it's him.\"":
                $ c_chapter4_4 = 2
                $ hel -= 1
                $ notice += 1
        if c_chapter4_4 == 1:
            he "{i}(beaming){/i} I told you. Princes are very good at asking quietly."
        if c_chapter4_4 == 2:
            $ clue("Helios's list: the Duke of Makerel's household brought three uninspected carriages across the border this year.")
            he "{i}(a small pause, then a warm smile){/i} You're very loyal. Even to people who threatened your friends. That's a rare thing. I hope I'm worth that much to you one day."

label s4_3:
    $ location_card("Hollustia Academy, the Headmaster's office", "Afternoon")
    scene bg headmaster_office_day with dissolve
    $ cue_music("ceremonial organ, distant, through the wall")
    $ show_day("Day 43")
    "The summons comes on a card with the academy seal. {i}The Headmaster will see Lord Gullielmo at the fourth bell.{/i}"
    "His office is at the top of the bell tower, a round room full of books, with a window that looks out over the whole academy. From up here, I can see everything. The library. The dormitory gate. The alchemy hall, and the iron grate in the yard outside it."
    "The Headmaster doesn't ask me to sit. He stands at the window with his hands behind his back."
    hm "Young Gullielmo. You have been spending a great deal of time in the archive."
    th "He knows. Of course he knows. Everyone knows everything here except me."
    hm "I was a student here once, you know. Fifty years ago. I sat where you sat in the Great Hall and recited the same words. I've recited them every morning since."
    hm "Curiosity is a fine thing in a scholar, Lord Gullielmo. It is a dangerous thing in a subject. A scholar asks why. A subject asks only how he may serve."
    hm "So. What do we say?"
    menu:
        "Recite the motto":
            $ c_chapter4_5 = 1
            $ trust += 1
            $ susp -= 1
        "Say nothing":
            $ c_chapter4_5 = 2
            $ susp += 1
            $ courage += 1
        "Ask him why sixty years of pale-haired students \"withdrew\"":
            $ c_chapter4_5 = 3
            $ susp += 2
            $ courage += 2
            $ trust -= 1
    if c_chapter4_5 == 1:
        tr "Let our Kingdom be Everlasting. Let our Love for her be Immortal."
        hm "{i}(turning from the window, his face softening){/i} Good. Good. Then we understand each other."
        hm "Go back to your lectures. Go to the festival next year. Make friends with the living, Lord Gullielmo."
        th "He believes it. Every word. That's worse than if he were lying."
        th "Or he's very good at looking as though he believes it. A man who prepares withdrawal papers early knows they'll be needed. He stays on my list."
    if c_chapter4_5 == 2:
        "The silence stretches. Out of the window, a flock of pigeons lifts off the library roof and settles again."
        hm "I see."
        hm "{i}(his smile thinning){/i} Your father will be written to. I am sure the Marquis will know how to help his son remember his duty."
    if c_chapter4_5 == 3:
        tr "Headmaster. I've seen the files. Sixty years of students with grey-white hair, all withdrawn to their families, all with notes in the margin. Lady Demetive's notice was signed the day before she disappeared. Why?"
        "He turns from the window, very slowly. For a moment I think he's going to shout."
        "He doesn't. He just looks tired."
        hm "Because the Pale Curse is cruel, my boy, and families wish to grieve in private. We prepare the papers early because we have learned, over many years, exactly when they will be needed."
        hm "And because the kingdom asks us not to pry into private grief. It is not our place. It is not anyone's place."
        hm "Let our Kingdom be Everlasting, Lord Gullielmo. Please. Say it with me."
        th "He isn't hiding anything. He simply cannot imagine asking. That's what this place does to people. It makes not asking feel like love."
    $ clue("The Headmaster prepares withdrawal papers early \"because we have learned exactly when they will be needed\". He believes every word.")
    scene bg dorm_room_evening with dissolve
    $ cue_music("northern theme, a single violin")
    "Two days later, two letters arrive from the north on the same afternoon."
    "The first is in Father's square, heavy hand."
    "Father (letter)" "Tristan. The Headmaster writes that you have been neglecting your studies to dig through old records. I do not know what you are looking for, and I do not wish to know. Our house holds the north by the crown's favour. Do not spend it on ghosts. Your father."
    "The second is in Mother's."
    "Mother (letter)" "My darling. Your father is angry, which means he is frightened. I am frightened too, but not of the Headmaster."
    "Mother (letter)" "I won't ask what you've found. I know that look of yours from the way you write. You looked like that before you left, in her room."
    "Mother (letter)" "Whatever it is, remember your promise. Come home."
    "Mother (letter)" "P.S. Felix says to tell you: watch your left side. He says you'll know what he means."
    th "My left side. My shoulder. The side the claws took."
    menu:
        "Write back to Mother and tell her about the brooch":
            $ c_chapter4_6 = 1
            $ mom += 1
            $ courage += 1
        "Write back to both and promise to stop":
            $ c_chapter4_6 = 2
            $ trust += 1
            $ easy_life += 1
            $ fam += 1
        "Don't write back at all":
            $ c_chapter4_6 = 3
            $ fear += 1
            $ insomnia += 1
    if c_chapter4_6 == 1:
        "I write three drafts and burn two. In the last one I write only: {i}Mother, the brooch that came with Penny. The gull over the wave. Please keep it somewhere safe, and show it to no one. I'll tell you why when I come home. I promise.{/i}"
    if c_chapter4_6 == 2:
        "I write it twice, once to each of them, in my neatest hand. {i}I'm sorry. I'll stop. I'll study.{/i}"
        "It's the easiest letter I've ever written. My hand doesn't shake once."
        th "Liar."
    if c_chapter4_6 == 3:
        "I put both letters in the drawer of my desk and close it. I'll write tomorrow. I'll write when I know what to say."
        "I don't write on the next day and the day after that."

label s4_4:
    $ location_card("Hollustia Academy, the library", "Morning")
    scene bg library_day with dissolve
    $ cue_music("none")
    $ show_day("Day 46")
    if careful and susp < 2:
        "The library is open. The librarian is at his desk, squinting at nothing, a fresh cup of tea by his elbow that he must have made himself."
        li "{i}(very quietly, not looking up){/i} Northern boy. Come here. Lean down. My voice isn't what it was."
        li "I went into the oldest drawer last night. The one before the archive was even an archive. Not a record. A builder's plan."
        "He slides a folded sheet of brown paper across the desk, under a copy of {i}Comportment for the Young Noble{/i}."
        li "The alchemy hall, a hundred and ten years ago, when it was rebuilt after a fire. There's a storeroom at the back. And behind the storeroom, a stair. Going down."
        li "\"To the lower works.\" Bricked over since, the masons' note says."
        $ clue("The librarian's builder's plan: a hidden stair behind the alchemy storeroom, \"to the lower works\", supposedly bricked over a hundred years ago.")
        li "They say a lot of things."
        li "And boy. Burn that the moment you've memorised it. I'm old. I've had my life. You haven't had yours yet."
        menu:
            "\"Come with me. Leave the academy. Go somewhere safe.\"":
                $ c_chapter4_7 = 1
                $ courage += 1
            "\"Thank you. I won't forget this.\"":
                $ c_chapter4_7 = 2
                $ libr += 1
        if c_chapter4_7 == 1:
            li "{i}(a dry, wheezing laugh){/i} Somewhere safe. At my age, the only safe place is the one they bury you in."
            li "No, northern boy. I've hidden in this library for forty years. Somebody should stay and keep the records honest. Even if nobody ever reads them."
        if c_chapter4_7 == 2:
            li "Don't thank me. Find her. Bring me back my tea."
        $ librarian = "alive"
    else:
        "The library is closed."
        "There's a notice pinned to the door, in fresh ink, in the Headmaster's own hand."
        th "The library is closed today as a mark of respect. Master Librarian, who served Hollustia faithfully for forty years, was found in the archive at dawn. It is believed that, troubled by his failing sight, he took his own life. Let our Love for her be Immortal."
        "I read it three times. The words don't change."
        th "He read the margins to me by candlelight. With his glass pressed against the paper. Every word."
        th "He said, \"I've had my life. You haven't had yours yet.\""
        th "No. He never said that. I'm making it up. I'm making it up so that it means something."
        $ cue_sfx("heartbeat, too fast")
        show vignette with dissolve
        "My chest goes tight. My breath comes short and high, the way it did in Penny's room. The corridor tilts."
        th "Count. Find something real."
        th "The notice. Thirty-one words. The pins. Four. The door. Oak. Iron studs. One. Two. Three..."
        if rud >= 3:
            "A hand on my good shoulder. Rudiger. He doesn't say anything. He just stands there, solid as a wall, until I can count past ten."
        else:
            "Nobody comes. Students walk around me the way they walked around Safrene. I count the iron studs on the library door until I can stand up straight, and then I walk to my lecture and sit down, and nobody asks me anything."
        pd "{i}(passing in the corridor, pausing beside me){/i} A sad business, Lord Gullielmo. He was very old. Very tired."
        pd "Some wounds, opened, only bleed again. I did tell you."
        "He walks on. His hands are folded in front of him, like a priest's."
        th "I asked him for help, and he died for it."
        th "That's twice now. Safrene. The librarian. Everyone who gets close to this, dies."
        th "And everyone around me is close to it now."
        $ librarian = "dead"
        $ fear += 2
        $ guilt += 1
        $ clue("The librarian was found dead in the archive, \"troubled by his failing sight\". The Diplomacy professor: \"I did tell you.\"")

label s4_5:
    $ location_card("Hollustia Academy, Tristan's room", "Night")
    scene bg dorm_room_night with dissolve
    $ cue_music("deduction theme, a ticking clock over low strings")
    $ show_day("Day 46, night")
    "Notes cover the floor. Names, dates, crests, margins, ribbons, claw marks. A map of everything I'm not supposed to know."
    "Rudiger sits against the door, so nobody can open it without moving him first."
    ru "You haven't slept in three days, young master."
    tr "I'm thinking, Rudiger."
    ru "Then think out loud. It's easier to keep watch over a man who's talking."
    th "All right. Out loud."
    th "Sixty years of grey-haired students, \"withdrawn\". Papers signed before they vanish. A cleaner who scrubs the room before breakfast. A guard who \"finds\" a ribbon. Binding salts. Claw marks. A sun on the seal."
    th "Who could make sixty years of children disappear from inside these walls?"
    $ deduction_banner()
    menu:
        "\"The Headmaster. He signs every withdrawal.\"":
            $ c_chapter4_8 = 1
            $ wrong += 1
        "\"Vashford. Makerel's family, and their uninspected carriages.\"" if helios_list:
            $ c_chapter4_8 = 2
            $ wrong += 1
            $ trust += 1
        "\"I'm missing something. There's more to this than the people I can see.\"":
            $ c_chapter4_8 = 3
            $ right_ch4 = True
            $ courage += 1
        "\"Maybe it really is the curse. Maybe I'm seeing patterns because I want to.\"":
            $ c_chapter4_8 = 4
            $ easy_life += 2
            $ fear += 1
    if c_chapter4_8 == 1:
        th "He signs them. But he signs them the way he recites the motto. With his whole heart, and without a single question."
        th "He'd sign his own death warrant if it carried the right seal."
        th "Wrong. He's a tool, not a hand. And I've spent three days aiming at the tool."
    if c_chapter4_8 == 2:
        th "Three carriages. Uninspected. It fits."
        th "Except the files go back sixty years. Ester wasn't born. His father was a boy. And Vashford doesn't sign Hollustia's withdrawal notices."
        th "Helios gave me that list. Helios meant well. But a list is only an answer if you've already decided on the question."
    if c_chapter4_8 == 3:
        th "Someone with keys to the dormitories and the archive and the alchemy hall. Someone who can make the Headmaster prepare the papers early."
        th "Someone who can turn a librarian's death into a suicide overnight, and an illiterate porter into a man who writes confessions."
        th "The cleaner. The guard. Maybe the Diplomacy professor, with his soldier's hands and his priest's devotion."
        th "And above them, someone I can't see yet. Someone whose seal is a sun."
        th "Not a curse. A machine. And someone is turning the handle."
    if c_chapter4_8 == 4:
        th "Maybe I'm just a boy who lost his sister and needs it to mean something."
        th "Maybe the claw marks were old. Maybe the ribbon was always dry. Maybe the librarian really was tired of his eyes."
        th "Maybe."
        ru "{i}(very quietly){/i} Young master. You don't believe that. I can see you don't."
        th "No. I don't. But it would be so much easier if I did."
    if wrong >= 2:
        jump ending_framed
    else:
        jump s4_6
    jump chapter4_after_ending_framed

label ending_framed:
    scene bg dorm_room_morning with dissolve
    $ cue_music("bad ending theme, a single bell tolling")
    $ cue_sfx("boots in the corridor, a door forced")
    "They come at dawn."
    "Four academy guards and a captain of the city watch, with the dormitory guard behind them, holding the lantern. Rudiger tries to block the door. They put him on the floor so fast I don't even see it happen."
    "Watch Captain" "Lord Tristan von Gullielmo."
    "They find the notes under my floorboards, exactly where I hid them. Names, dates, crests. Sketches of an academy nobody else has seen. A list of grey-haired students going back sixty years, written in a northern cipher that looks exactly like an occultist's code."
    "They find binding salts in the seams of my coat, from the windowsill."
    "They find the torn page with Safrene's handwriting. {i}I am grateful to you, Tristan.{/i}"
    "Watch Captain" "Lord Tristan von Gullielmo, you are under arrest for the practice of forbidden arts, and for the disappearance of Lady Safrene von Demetive."
    tr "That's insane. I was trying to find her. I was trying to..."
    "Dormitory Guard" "{i}(to the captain, mildly){/i} He was seen in the west wing the night after she vanished, sir. Asking questions. Looking at her windowsill."
    "Dormitory Guard" "And there was the porter, too. And the librarian. Everyone he talked to ended up dead."
    th "Two wrong guesses. Two people who paid for them. And every one of my mistakes is written down in my own hand."
    scene bg black with dissolve
    "The trial is short. My father doesn't come. He sends a letter disowning me, to protect the house."
    "Mother comes. They don't let her in."
    "The kingdom has its culprit. The withdrawals continue."
    "And somewhere beneath the academy, something that wears my sister's face waits for the next one."
    call ending_card("ENDING 4: FRAMED")
    $ unlock_ending("Framed")
    return
label chapter4_after_ending_framed:
    pass

label s4_6:
    $ location_card("Hollustia Academy, the window, the cloister, the library", "The next two days")
    scene bg dorm_window_night with dissolve
    $ cue_music("tense, low")
    $ show_day("Day 47")
    "I stop sleeping at night and start watching instead."
    "From my window, I can see the alchemy hall and the yard in front of it. The iron grate in the cobbles. The guard's lantern, moving on its rounds."
    if librarian == "alive":
        "I've memorised the builder's plan and burned it, as he told me. The storeroom at the back of the alchemy hall. A stair behind the far wall. \"To the lower works.\""
    if librarian == "dead":
        th "I don't have a plan. I don't have a map. I have binding salts on a windowsill, a requisition \"for the lower works\", and a light that shines up through a grate in the ground."
        th "It'll have to be enough."
    "At the second bell past midnight, I see it."
    "The cleaner in the grey smock comes out of the east wing carrying a long canvas sack over one shoulder. It's heavy. Heavy enough that even he has to adjust it twice. He walks across the yard to the alchemy hall, unlocks the side door, and goes in."
    "He doesn't come out."
    $ clue("The cleaner carried a heavy sack into the alchemy hall at the second bell after midnight and never came out. Then the light came up through the grate.")
    "Ten minutes later, the light comes up through the grate again. Pale. Flickering. Like a candle a long way underground."
    if laviene == "accepted":
        scene bg cloister_day with dissolve
        "Laviene finds me in the cloister the next afternoon. She sits beside me on the fountain's edge without being asked, which she has never done in her life."
        lv "The guard walks the east wing at the tenth bell and the first bell after midnight. Then he goes to the alchemy yard and stays there until the third. Every night. My maid's sweetheart works in the kitchens. He sees the lantern."
        lv "I don't know what you're going to do, Tristan. I don't want to know."
        lv "But if you're going to do something stupid, do it just after the first bell, while he's walking the east wing. That's the only time the yard is empty."
        tr "Laviene. Thank you."
        $ clue("Laviene: the alchemy yard is empty just after the first bell after midnight, while the guard walks the east wing.")
        lv "{i}(standing, not looking at me){/i} Don't. If you thank me, I'll have to admit I helped."
        $ lav += 1
    scene bg library_third_floor_day with dissolve
    $ cue_music("library theme")
    $ show_day("Day 48")
    "Helios is in the window seat, with a plate of honey cakes he's clearly brought for me."
    he "You've stopped coming to lunch. I counted. Five days."
    tr "I've been busy."
    he "{i}(studying my face){/i} You've got the look of a man who's planning something. Felix's look, from your stories. The one before a hunt."
    th "I never told him Felix had a look before a hunt."
    th "Did I? I've told him so much. I must have."
    he "Whatever it is, be careful, Tristan. I mean that. I've only just got a friend. I'd hate to lose him to something silly, like failing Comportment."
    menu:
        "\"I'll be careful. I promise.\"":
            $ c_chapter4_9 = 1
            $ hel += 1
        "\"What makes you think I'm going anywhere in the dark?\"":
            $ c_chapter4_9 = 2
            $ notice += 1
        "Tell him you're going to look beneath the alchemy hall":
            $ c_chapter4_9 = 3
            $ hel += 2
            $ told_helios_lab = True
    if c_chapter4_9 == 1:
        he "{i}(beaming){/i} Good. Have a honey cake. You can't do anything silly with a mouth full of honey cake. I've tried."
    if c_chapter4_9 == 2:
        he "{i}(laughing){/i} Everyone goes somewhere in the dark eventually, Tristan. I just hope you take a lantern."
    if c_chapter4_9 == 3:
        "He goes very still. For one moment, the warm light in his face isn't there at all, and what's left behind it is perfectly smooth and perfectly calm, like the surface of deep water."
        "Then he smiles again."
        he "Beneath the alchemy hall? How exciting. Like a story. You'll have to tell me everything you find."
        he "Every single thing."
    scene bg dorm_room_night with dissolve
    $ cue_music("night theme")
    "That night, Rudiger cleans his sword, slowly and properly, the way Felix taught both of us. He doesn't ask what it's for."
    ru "The young master is going through a wall tomorrow night."
    tr "How do you know?"
    ru "You've counted the bricks in that wall in your sleep twice this week. Out loud."
    "I don't say anything."
    ru "I'm coming."
    tr "Rudiger..."
    ru "We'll argue about it tomorrow. You'll lose. Go to sleep."
    th "Tomorrow night. Just after the first bell."
    th "I'm coming, Penny."
    th "I'm coming, Safrene."
    call chapter_end("End of Chapter 4")
    jump chapter5
