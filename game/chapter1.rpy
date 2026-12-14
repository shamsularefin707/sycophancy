## Chapter 1 — generated from the script doc by tools/convert.py. Do not edit by hand;
## fix the script or tools/patches.py and re-run the converter.

label chapter1:
    call chapter_card("Chapter 1: The Entrance Exam")

label s1_1:
    $ location_card("Gullielmo Manor, Tristan's bedroom", "Morning")
    scene bg manor_bedroom_day with dissolve
    $ cue_music("northern theme, low strings, wind")
    $ show_day("40 days until the Hollustia entrance exam")
    "I must have slept again, because the next thing I know there is daylight on the floorboards, thin and white, the colour of northern spring."
    "Rudiger is already laying out clothes. He does it with the seriousness other people save for laying out swords."
    ru "Good morning, young master. You slept three more hours after I left. I call that a victory."
    tr "You call everything a victory."
    ru "I was raised in a stable. Everything since has been a victory."
    "I sit up. The scar pulls, the way it always does in the mornings, and I roll my shoulder until it stops complaining."
    "Through the window, Gullielmo land runs north until it meets the dark line of the forest. Beyond the forest, the Vashford Empire. Behind us, the rest of Aionia, which mostly remembers the north exists when it needs soldiers or furs."
    "I like it that way. Nobody in the capital is watching the north. Nobody expects anything from a Marquis's second-best son of a quiet province. Well. Only son. But second-best is how I feel about it."
    ru "The Marquis returned from the border fort last night."
    tr "Last night? Nobody woke me."
    ru "You were asleep, young master. (Briefly). Nobody dared."
    ru "He asked for you at breakfast. He said, and I quote, \"Tell him to wear something that looks like ambition.\""
    tr "I don't own anything that looks like ambition."
    ru "{i}(holding up a dark blue coat){/i} I took the liberty."
    th "Forty days. Forty days until the entrance exam for Hollustia Academy, where the kingdom turns noble children into ministers, judges and generals."
    th "I don't want to be any of those things. I want to be a man who reads by the fire and dies of old age with no one asking him anything."
    "{i}I suspect{/i}{i} Father has other plans.{/i}"

label s1_2:
    $ location_card("Gullielmo Manor, the dining hall", "Morning")
    scene bg manor_dining_day with dissolve
    $ cue_sfx("cutlery, a fire crackling")
    "The dining hall is too big for three people. It was built for a family that held feasts. Now it holds us."
    "Father sits at the head of the table, still wearing his riding boots, mud and all. The Marquis of Gullielmo is a broad, grey man who talks to his son the way he talks to his officers: briefly, and assuming obedience."
    "Mother sits on his right. She is smaller than him in every way except one. When she decides something, the whole manor bends."
    "And on the left side of the table, across from me, there is a fourth chair."
    "It is set every morning. Plate, cup, knife, a folded napkin. Nobody sits in it. Nobody moves it. The servants dust it like an altar."
    "Penelope's chair."
    th "Ten years. Mother still has them set her place."
    mo "Good morning, Tristan. You look tired."
    tr "I always look tired, Mother."
    mo "Then you always worry me."
    fa "Sit. Eat. Then we'll talk about the examination."
    "I sit. I eat. The bread is warm and the butter is from the estate's own cows, and none of it tastes like anything, because Father is watching me chew."
    fa "Forty days. Your tutor tells me your alchemy is adequate, your history excellent and your mathematics unremarkable. Felix tells me your swordsmanship is, and I quote, \"stubborn.\""
    tr "That's practically a compliment, from Felix."
    fa "It isn't. Hollustia admits two hundred students from the whole of Aionia. Every noble house sends its children. Half the merchant guilds send their brightest. You will not walk in on your name alone."
    fa "I expect you to place in the top half."
    menu:
        "\"I'll sit the exam, Father. I'll do my best.\"":
            $ c_chapter1_1 = 1
            $ fam += 1
        "\"What if I don't want to go? I could manage the estate accounts here.\"":
            $ c_chapter1_1 = 2
            $ fam -= 1
            $ easy_life += 1
        "Say nothing and keep eating":
            $ c_chapter1_1 = 3
    if c_chapter1_1 == 1:
        fa "Your best is all I ask. Your best, and the top half."
        th "Of course."
    if c_chapter1_1 == 2:
        "The fire crackles. A servant freezes halfway to the table with a jug of milk."
        fa "Manage the estate accounts."
        tr "Someone has to. And I'd be good at it. Nobody dies of accounts."
        fa "People die of accounts every day, boy. They just die slowly, in places you never visit."
        fa "The north holds Aionia's border with an empire that would like nothing better than to swallow it. Our house holds the north. One day you will hold our house. You cannot do that from behind a ledger."
        mo "{i}(quietly){/i} Leopold."
        fa "{i}(exhaling){/i} Forty days, Tristan."
    if c_chapter1_1 == 3:
        fa "Silence is not an answer."
        tr "It's a very old one, though. Our ancestors used it constantly."
        "Mother hides a smile behind her cup. Father doesn't."
        fa "Forty days."
    mo "There will be students from every corner of the kingdom at Hollustia. Perhaps you'll find friends. Real ones."
    tr "I have Rudiger."
    mo "Rudiger is family. I said friends."
    "She reaches across and straightens the napkin at Penelope's place, without looking at it, the way you'd brush hair out of a child's eyes."
    th "Real friends. People who will ask questions. People I'd have to answer."
    th "I'm not sure that's something I want."

label s1_3:
    $ location_card("Gullielmo Manor, the training yard", "Late morning")
    scene bg manor_yard_day with dissolve
    $ cue_sfx("wooden swords, boots on frozen mud")
    fx "Again."
    "Uncle Felix is fifty-two years old and moves like he's thirty. He has a grey beard cut close, a knight commander's cloak he never wears to practice, and a voice that can stop a horse."
    "He's also the reason I'm alive."
    "I lunge. He sidesteps. His practice sword taps my wrist, lightly, which is somehow worse than if he'd hit it hard."
    fx "Your feet are thinking. Your arms are thinking. Your head is thinking. Pick one, little lord, and let the others do their jobs."
    tr "I'm not little anymore, Uncle."
    fx "You'll always be little to me. I carried you out of a forest once. That makes it permanent."
    "I lunge again. This time he has to parry properly. He grins."
    fx "Better. Rudiger, take over. Show the young master what a stable boy does to a lord who hesitates."
    "Rudiger steps up, practice sword loose in one hand. He doesn't hesitate. He never hesitates. Three exchanges, and his blade is resting against my collarbone."
    ru "Sorry, young master."
    tr "You're not."
    ru "No. But it seemed polite to say."
    "I sit on the edge of the water trough, breathing hard. Felix sits beside me and hands me a flask of water."
    fx "You know what your problem is?"
    tr "I'm sure you'll tell me."
    fx "You're good at everything. Sword, alchemy, books, riding, numbers. You're good at all of it. And you're the best at none of it."
    fx "Most men pick one thing and give their whole life to it. You spread yourself thin so that nothing can ever get all of you."
    th "That's not a sword lesson. That's an accusation."
    menu:
        "\"Maybe I don't want to give anything my whole life.\"":
            $ c_chapter1_2 = 1
            $ courage -= 1
        "Ask about the forest":
            $ c_chapter1_2 = 2
            $ courage += 1
    if c_chapter1_2 == 1:
        fx "No. I don't suppose you do. Not after that night."
        "He looks north, toward the dark line of trees."
        "Continue to the forest conversation."
    if c_chapter1_2 == 2:
        tr "Uncle Felix. That night. On the forest road."
        "He goes very still. He always does, when I bring it up. Like a man listening for a sound he's afraid of hearing again."
        fx "What about it?"
        tr "You've hunted that forest for twenty years. Have you ever seen a monster do what that one did?"
        fx "Kill guards, you mean? Every season."
        tr "No. Hit me, and leave me. And take only her."
        "He's quiet for a long time. Rudiger has stopped pretending to clean the practice swords."
        fx "No."
        fx "Monsters are hungry, or they're frightened, or they're defending something. They kill what's in front of them. They don't choose."
        fx "That one chose. It went through four of my men to reach that carriage, and it struck you like you were a branch in its way. And then it picked her up as gently as you'd pick up a sleeping cat."
        fx "I told your father that part. I have never told anyone else. We couldn't find that monster again either. Even the lord couldn't believe it."
        fx "It wasn't any beast I know. Grey hide, ridged like bark. Too many legs, bending wrong. It howled like nothing living. Twenty years in that forest, and I've never seen its like, before or since."
        fx "Your father didn't believe me at first. Then he wrote to the capital. Asked the crown for hunters, for soldiers, for anything."
        fx "They wrote back that northern forests breed northern stories, and the north should mind its own trees. The north has furs and soldiers, little lord. It doesn't have friends at court."
        tr "Why not?"
        $ clue("Felix: the monster went through four knights to reach the carriage and chose Penelope. \"The only thing worse than a monster that kills is a monster that's obeying someone.\"")
        fx "Because it makes no sense. And because the only thing worse than a monster that kills is a monster that's obeying someone."
        th "Obeying someone."
        th "I don't want that thought. I want to put it back where it came from."
        fx "{i}(standing, brisk again){/i} Enough. Forty days, little lord. If you're going to be best at nothing, at least be good at everything in front of the examiners. Again."

label s1_4:
    $ location_card("Gullielmo Manor, the front gate, then Penelope's room", "Afternoon to night")
    scene bg manor_gate_day with dissolve
    $ cue_sfx("cart wheels, a horse snorting")
    "A merchant's cart rattles up the drive in the afternoon, piled with crates of boots. Merekov boots, stamped with a little anvil. Half the knights in the north wear them."
    "A boy jumps off the back before the cart has stopped, nearly falls, and waves both arms at me like a man signalling a ship."
    nz "Young master Tristan! Young master!"
    tr "Nozel. You can just say Tristan."
    nz "I can't. My father would hear it from three villages away and come and hit me with a boot."
    "Nozel Merekov. Son of the bootmaker who supplies Father's knights. We have known each other since we were small enough to hide in his father's cart."
    "He is round-faced, quick, freckled, and constitutionally incapable of keeping a secret for longer than an afternoon."
    nz "I have news. Enormous news. Are you sitting down?"
    tr "I'm standing at a gate."
    nz "Sit on the gate, then. Listen. I'm sitting the Hollustia exam. The merit exam. The commoners' one."
    tr "Nozel. That's..."
    nz "Insane, yes, my mother said that. Hundreds of commoners sit it every year, and they take maybe forty of us. But my numbers are good. Better than yours."
    tr "Everyone's numbers are better than mine."
    nz "That's what I told my mother!"
    menu:
        "\"I'll help you study. We can practise together.\"":
            $ c_chapter1_3 = 1
            $ noz += 1
        "\"If you get in, I'll be glad to have someone I know there.\"":
            $ c_chapter1_3 = 2
            $ noz += 1
        "\"Why would you want to? It's a cage with nicer furniture.\"":
            $ c_chapter1_3 = 3
            $ trust -= 1
    if c_chapter1_3 == 1:
        nz "You'd do that? You'd actually... Young master, you're the best lord in the north. I'm telling everyone."
        tr "Please don't."
        nz "I'm telling everyone."
    if c_chapter1_3 == 2:
        nz "{i}(going pink){/i} Well. Somebody has to keep you out of trouble. Rudiger can't do it alone."
    if c_chapter1_3 == 3:
        nz "A cage with nicer furniture is still nicer furniture, young master. Some of us grew up on the floor."
        th "I deserved that."
    nz "And there's more news. From the capital. My father heard it from a cloth trader who heard it from a palace laundress."
    tr "So it's definitely true."
    nz "Listen! This year, Hollustia is taking transfer students from the Vashford Empire. Nobles. Some kind of peace gesture."
    nz "And the youngest prince is entering too. Prince Helios. The King's third son. They say he never appears in public. They say he's sickly, or shy, or very, very clever. Nobody's sure which."
    th "A prince and a handful of imperial nobles, all in one year. Father will want me to make friends with all of them."
    th "I'll want to make friends with none of them."
    scene bg manor_corridor_night with dissolve
    $ cue_music("the music-box lullaby, faint")
    "That night I can't sleep. I don't try very hard."
    "My feet take me down the east corridor, the way they always do when the house is quiet. To the door at the end, with the painted flowers Mother had done when Penelope turned four."
    scene bg penelope_room_night with dissolve
    "Nothing in here has moved in ten years."
    "A small bed with a quilt of blue squares. A row of wooden animals on the windowsill. A pair of tiny boots by the wardrobe, Merekov boots, the smallest they ever made. A hairbrush on the dresser, with a few grey-white hairs still caught in its bristles."
    "I pick up the brush. I don't mean to."
    th "She hated having her hair brushed. She'd run, and Mother would chase her down the corridor, and I'd laugh until I fell over."
    th "Thirty-two. Thirty-three. You skipped one, brother."
    "My chest tightens. My breath goes short and high. The room tilts, slowly, like the carriage tipping."
    $ cue_sfx("heartbeat, too fast")
    show vignette with dissolve
    th "No. Not here. Not now."
    th "Count. Find something real."
    th "The wooden animals. A horse. A bear. A fox. A... a... what is that one. What is that one. I can't..."
    mo "Tristan."
    "She's in the doorway in her nightgown, a shawl around her shoulders. She doesn't ask what I'm doing. She has never once asked."
    "She sits on the edge of the small bed and pats the quilt beside her. I sit. She takes the hairbrush gently out of my hand and puts it back exactly where it was."
    mo "Breathe with me. In. And out."
    mo "The last one is an owl. Felix carved it for her. She said it looked like a potato with opinions."
    "I laugh. It comes out cracked, but it comes out. The room stops tilting."
    tr "Mother. Why do you still set her place at breakfast?"
    "She looks at the tiny boots for a long time."
    mo "Because I never saw her die. And until I do, I am not allowed to stop being her mother."
    mo "The night I brought her home, she was so small. She fit in one of your father's gloves. I promised her I would never let anyone take her."
    mo "I'm not good at breaking promises, Tristan. Even ones that are already broken."
    menu:
        "\"Do you ever think she might still be alive?\"":
            $ c_chapter1_4 = 1
        "Hold her hand and say nothing":
            $ c_chapter1_4 = 2
            $ mom += 1
    if c_chapter1_4 == 1:
        mo "Every day. And every day I'm ashamed of it. With that hair, even if she lived, the sickness..."
        "She stops."
        mo "It doesn't matter. Go to the capital, Tristan. Pass their exam. Make your father proud and make me less afraid."
    if c_chapter1_4 == 2:
        "Her hand is cold and thin. We sit together in the dark of my sister's room for a long time, and neither of us counts anything."
        mo "Go to the capital, Tristan. Pass their exam. Make your father proud and make me less afraid."
    mo "And promise me one thing."
    tr "Anything."
    mo "Come home. Whatever happens there. Whatever you find. Come home."
    tr "I promise."
    th "I'm not good at breaking promises either. I didn't know yet how much that would cost."

label s1_5:
    $ location_card("The southern road, then the capital gate", "Thirty-five days later")
    scene bg road_south_day with dissolve
    $ cue_music("travelling theme, lighter")
    $ show_day("5 days until the exam")
    "We don't take the forest road. We never take the forest road. Father's coachmen go the long way, east along the river and then south through farmland, and it adds four days to the journey, and nobody ever says why."
    "Nozel rides with us. Father offered him a seat in the second carriage when he heard about the merit exam, which Nozel took to mean he was practically adopted."
    nz "{i}(leaning out of the second carriage){/i} Young master! Young master, look! A cow!"
    tr "We have cows in the north, Nozel."
    nz "Not southern cows! Look how relaxed it is!"
    ru "{i}(on the box beside the driver){/i} He has said that about every animal since the river."
    tr "I know. I've been counting."
    th "Not trees. Cows. That's progress."
    "The land softens as we go south. Fewer pines, more fields. Stone walls instead of timber palisades. Villages with bell towers instead of watchtowers."
    "By the third day, I see my first chapel to King Arthur, a small white building at a crossroads with a painted statue of a bearded man holding a sheaf of wheat in one hand and a sword in the other."
    nz "That's him, isn't it? Arthur the Everlasting. My grandmother prayed to him for good weather."
    tr "He was a king, Nozel. Not a saint."
    nz "In the south he's both. Look, someone's left flowers."
    th "Fresh flowers, for a man who died a thousand years ago."
    scene bg capital_gate_day with dissolve
    $ cue_music("the capital theme, brass and bells")
    $ cue_sfx("crowds, hooves on stone, distant bells")
    "On the fifth day, the capital rises out of the plain."
    "Aionia's royal city is white stone stacked on white stone, climbing a long hill to the palace at the top, where gold-tipped towers catch the light. A wall rings the whole thing, high as five men. And over the main gate, cut into the stone in letters taller than I am:"
    "LET OUR KINGDOM BE EVERLASTING. LET OUR LOVE FOR HER BE IMMORTAL."
    nz "{i}(whispering){/i} Oh."
    ru "Impressive."
    th "It's a motto. It's just a motto. Every kingdom has one."
    "The gate guards check Father's seal and wave us through, and the city closes around us: noise, smells, a thousand people who have never heard of the north and never will."
    "I have never felt so far from the forest. I can't decide if that's a relief."

label s1_6:
    $ location_card("Hollustia Academy, the examination hall", "Morning")
    scene bg exam_hall_day with dissolve
    $ cue_music("tense, ticking strings")
    $ show_day("Exam day")
    "The examination hall holds five hundred desks in perfect rows, under a ceiling painted with the history of Aionia. Armies, harvests, coronations. In the centre of it all, King Arthur raising his sword over a burning forest."
    "Noble candidates sit on the left side of the hall. Merit candidates sit on the right. Nozel waves at me across the aisle until a proctor glares at him."
    "In the queue at the door, I hear my name."
    lv "Tristan von Gullielmo. I didn't think the north let you out."
    "Laviene von Grahamfell. The Duke's daughter. She has grown taller, sharper, and more expensive since the last time I saw her, at a winter ball when we were twelve, when she told me my dancing looked like someone falling down stairs."
    tr "Lady Laviene. It's been a while."
    lv "Four years. You stopped coming to the winter balls."
    tr "I stopped coming to anything."
    lv "I noticed."
    th "She noticed. That's either flattering or alarming."
    menu:
        "\"I'm sorry. I should have written.\"":
            $ c_chapter1_5 = 1
            $ lav += 1
        "\"I'm surprised you counted.\"":
            $ c_chapter1_5 = 2
            $ lav += 1
        "\"Good luck today.\"":
            $ c_chapter1_5 = 3
            $ lav -= 1
    if c_chapter1_5 == 1:
        lv "{i}(a pause, almost pleased){/i} You should have. You still can. I'll be at Hollustia. Obviously."
    if c_chapter1_5 == 2:
        lv "{i}(blushing){/i} I count everything, Tristan. Father says it's my only virtue."
    if c_chapter1_5 == 3:
        lv "I don't need luck. But thank you. Try not to fall down any stairs."
    "She moves off toward the front rows, where the ducal and princely houses sit. Heads turn as she passes."
    "Then heads turn the other way, and the queue does something strange. It parts."
    "A girl walks through the gap. Thin, straight-backed, in a plain grey dress that has been mended more than once. And her hair. Grey-white. Frost on a window."
    "The candidates on either side step away from her as if she's carrying a fever. Somebody behind me mutters it out loud."
    "Candidate" "Pale Curse. Why do they even let them sit the exam? And how is she still alive?"
    "The girl doesn't look at him. She doesn't look at anyone. She takes the desk at the very end of the back row, sets down her pen and ink, and waits."
    th "Penelope's hair. Exactly Penelope's hair."
    th "She'd be fifteen now. A year younger than this girl, maybe."
    th "But how is this girl alive past fourteen? Then maybe, if Penny were alive... just maybe..."
    th "And there it is again. The relief I felt about the Pale Curse. The monster I've become."
    th "Stop it. Stop doing this to yourself. Now is not the time... It's hard to breathe..."
    "I find my desk. A girl is already sitting at the next one, staring at her inkpot as if it might bite her."
    me "{i}(very quietly){/i} Sorry. Is this... are you... that's your desk. Yes. Sorry."
    tr "{i}(pulling myself together){/i} You... don't have to be sorry. I'm Tristan."
    me "Meriel. Sprefia. My father's a clerk at the palace. In the records office. That's not interesting, I don't know why I said it."
    tr "It's more interesting than anything I could tell you."
    me "{i}(a small smile){/i} The proctor at the front, the one with the long nose. He walks the left aisle every quarter hour and the right aisle every half hour. My father says he's done it for twenty years."
    tr "Why would your father know that?"
    $ clue("Meriel Sprefia: her father works in the palace records office. \"They record everything.\"")
    me "Records office. They record everything. Even proctors."
    $ cue_sfx("a bell")
    "Proctor" "Candidates. You have three hours. Turn your papers."
    "The written exam. Mathematics first. I get through it the way I get through most things: competently, without brilliance, double-checking everything twice."
    "Then history."
    "Question seven: {i}Describe how King Arthur von Aionia preserved the kingdom during the Elven Treason, and explain why the cleansing of the western woods was necessary for Aionia's survival.{/i}"
    "I know the answer. Every child in Aionia knows the answer. The elves of the western woods, secretive and proud, betrayed Aionia to the Kingdom of Escronia. They opened the border."
    "They burned human villages with their spellcraft. And King Arthur, grieving, marched west and ended them, and then marched on and swallowed Escronia whole, and the kingdom has stood ever since."
    "I write it out neatly. Three paragraphs. I use the word \"necessary\" twice, because the question did."
    th "Burned human villages. With spellcraft that could level a city?"
    th "Why only villages?"
    th "It doesn't matter. Nobody passes this exam by asking questions the question didn't ask."
    "I blot the page and move on."
    "At the end of the back row, the grey-haired girl has already put down her pen. She has finished every paper. She sits perfectly still with her hands in her lap while five hundred people scratch around her, as if she's used to waiting for everyone else to catch up."
    menu:
        "Glance back at her again":
            $ c_chapter1_6 = 1
        "Keep your eyes on your own paper":
            $ c_chapter1_6 = 2
    if c_chapter1_6 == 1:
        "She glances up at the same moment. Grey eyes. For one breath we look at each other across the whole hall."
        "Then she looks away, and I feel like I've been caught stealing."
        $ saf_seen = True
    if c_chapter1_6 == 2:
        "I keep my eyes down. Whatever she is, she isn't my sister. I have enough ghosts."

label s1_7:
    $ location_card("Hollustia Academy, the alchemy hall and the duelling floor", "Afternoon")
    scene bg alchemy_hall_day with dissolve
    $ cue_sfx("bubbling flasks, glass on glass")
    "The practical exam is in two parts. Alchemy first."
    "Each candidate gets a bench, a burner, a rack of reagents and a slip of paper. Mine reads: {i}Prepare a binding salt suitable for stabilising a volatile tincture. Present the dry salt for inspection.{/i}"
    "Binding salts. Simple, if you're careful, and lethal if you're not. You dissolve grey ash-ore in heated acid, add bitterroot, and let the water burn off until a fine grey crust forms."
    "The fumes are sharp enough to make your eyes water, and they cling to everything. My tutor in the north used to say you could smell a careless alchemist from three rooms away."
    "I work slowly. I measure everything twice."
    $ clue("Binding salts: a fine grey crust like ash, with a sharp, bitter smell that clings to everything.")
    "The crust forms on the glass: grey, fine as ash, with a smell like a bitter lemon dropped in a forge. I scrape it into the dish."
    "Examiner" "{i}(inspecting){/i} Clean. Dry. Correct grain. Adequate, Gullielmo."
    th "Adequate. The family word."
    "At the next bench, a broad-shouldered boy with sunburnt arms has set his acid on fire and is trying to put it out with his hat."
    fr "It's fine! It's fine. It's mostly fine."
    "Examiner" "Eston. Leave the hall."
    fr "But I'm not finished!"
    "Examiner" "Your bench is."
    scene bg duelling_floor_day with dissolve
    $ cue_sfx("crowd murmur, wooden swords")
    $ cue_music("martial theme")
    "The second part is swordsmanship. Each candidate fights one bout with practice blades against another candidate, while three knights from the academy watch and mark."
    "The herald reads the pairings. My name. And then:"
    "Herald" "Fredrich von Eston."
    "The boy from the alchemy hall walks onto the floor still smelling faintly of burnt hat. He grins at me as if we're old friends."
    fr "You're the northerner. Gullielmo. They say northerners can't hold a sword because their hands are always frozen."
    tr "Who says that?"
    fr "Me, mostly. I'm trying to make it popular."
    fr "Fredrich von Eston. Southern lands, under the Duke. I set my alchemy on fire, so I need to win this, or my father will set me on fire."
    "In the gallery above the floor, I see Laviene, arms folded, watching. Nozel, waving both hands. And at the end of the gallery, alone, with a space on either side of her, the grey-haired girl."
    th "Everyone's watching. Everyone's going to remember this."
    th "If I win, I'm noticed. If I lose badly, I'm noticed. If I lose well, maybe nobody looks at me twice."
    "Knight Examiner" "Begin."
    "Fredrich comes at me like a falling tree. He's strong. He's very, very strong. And he fights like Felix said I think: all at once, with everything."
    "I parry twice. My arms ring with it. On the third blow, I see it. He drops his left shoulder before every big swing. Every single time."
    menu:
        "Use the opening and win":
            $ c_chapter1_7 = 1
            $ fred_bout = "won"
            $ fri += 1
            $ notice += 1
            $ courage += 1
        "Fight honestly, but don't take the risk, and lose narrowly":
            $ c_chapter1_7 = 2
            $ fred_bout = "close"
            $ fri += 2
            $ selfishness += 1
            $ easy_life += 1
        "Lose on purpose, quickly":
            $ c_chapter1_7 = 3
            $ fred_bout = "threw"
            $ notice -= 1
            $ easy_life += 1
    if c_chapter1_7 == 1:
        "He drops his shoulder. I step inside the swing instead of away from it, the way Felix taught me, the way that feels like walking into a fire. My blade taps his ribs."
        "Knight Examiner" "Point. Gullielmo."
        "The gallery makes a noise. Nozel makes a much louder one."
        fr "{i}(staring, then laughing){/i} You saw it. My shoulder. Everyone in the south has been too polite to tell me for six years."
        fr "I'm going to hate you for about an hour, and then I'm going to buy you a drink."
        tr "I don't drink."
        fr "Then I'll drink it for you. That's friendship."
        tr "I don't think being friends with me will help you, though."
        fr "Who cares whether it matters or not?"
    if c_chapter1_7 == 2:
        "I see the opening. I don't take it. Stepping into that swing would mean trusting myself completely, and I don't know how to do that."
        "We trade blows for a long minute. I hold him. I hold him longer than anyone in the gallery expects. Then his blade slides past mine and taps my collar."
        "Knight Examiner" "Point. Eston."
        fr "{i}(breathing hard, clapping my shoulder, the bad one){/i} You saw my shoulder. I watched you see it. Why didn't you take it?"
        tr "I'm not sure."
        fr "That's the most honest thing anyone's said to me since I got to the capital. You're all right, northerner."
    if c_chapter1_7 == 3:
        "I let his second blow through. It catches me across the forearm, hard enough to sting."
        "Knight Examiner" "Point. Eston. That was quick."
        "Fredrich doesn't celebrate. He looks at me, frowning, the way you'd look at a horse that refused a fence it could clear."
        fr "You dropped your guard. On purpose. I felt it."
        tr "You're imagining things."
        fr "I'm not clever, Gullielmo, but I'm not stupid either. Next time, fight me properly. Or don't fight me at all."
        th "In the gallery, Laviene's eyes narrow. She saw it too."
    "As I leave the floor, the grey-haired girl is already gone from the gallery. In the empty space where she sat, someone has scratched two words into the wooden rail."
    th "PALE WITCH."
    "I rub at it with my sleeve. It doesn't come off."

label s1_8:
    $ location_card("Hollustia Academy, the results board", "Morning, three days later")
    scene bg results_board_day with dissolve
    $ cue_sfx("a crowd pressing forward, paper rustling")
    $ cue_music("tense, then lifting")
    "The results go up on a board outside the main gate, on long sheets of parchment nailed to oak. Two hundred names, ranked. Below them, a hundred more names marked {i}reserve{/i}. Below that, nothing. The rest of the five hundred simply aren't there."
    "The crowd is ten deep. Rudiger goes first, using his shoulders the way other people use apologies."
    ru "Young master. Fifty-eighth."
    tr "Out of two hundred?"
    ru "Out of two hundred. The top half. The Marquis will be insufferable."
    th "Fifty-eighth. Not brilliant. Not shameful. Exactly the kind of number nobody remembers. Good."
    if fred_bout == "won":
        th "The examiners noted the bout. My swordsmanship mark is higher than my history. Felix will never let me forget it."
    if fred_bout == "threw":
        th "My swordsmanship mark is the lowest on my whole sheet. Somebody has written a single word next to it in red ink. \"Unwilling?\""
    "A shriek from the merit side of the board."
    nz "I'M ON IT! Young master! I'm on it! Thirty-first of the merit list! Thirty-first!"
    "He crashes into me hard enough to knock my breath out."
    menu:
        "Hug him back":
            $ c_chapter1_8 = 1
            $ noz += 1
        "\"Nozel, people are staring.\"":
            $ c_chapter1_8 = 2
    if c_chapter1_8 == 1:
        nz "{i}(muffled){/i} My mother is going to faint. My father is going to make boots about it. A whole line. The Hollustia Boot."
    if c_chapter1_8 == 2:
        nz "Let them stare! Staring is free! That's what your mother always says!"
        "{i}It is what she always says. I didn't know he'd been eavesdropping{/i}{i}.{/i}"
    fr "{i}(from somewhere in the crowd){/i} Hundred and ninety-sixth! I'm in! I set fire to an exam hall and I'm in!"
    me "{i}(appearing at my elbow, quietly){/i} Twenty-second. I didn't think I'd... sorry. Twenty-second. Hello again."
    tr "Meriel. Congratulations."
    me "Lady Laviene is fourth. She's already pretending she expected third."
    "Then the crowd goes quiet in a strange, rippling way, starting at the front of the board and moving back."
    "I look up at the very top of the first sheet."
    "First place: SAFRENE VON DEMETIVE."
    "Candidate" "Demetive? The eastern Counts? They lost everything 8 years ago."
    "Candidate" "It's the pale one. The witch. First place."
    "Candidate" "She must have cheated. They can't let a pale sickness girl take first."
    "At the edge of the crowd, alone, the grey-haired girl reads her own name. Her face doesn't change at all. Then she turns and walks away through the gate, and the crowd opens to let her pass, the way water opens around a stone."
    th "Safrene von Demetive."
    $ clue("Safrene von Demetive placed first of all candidates. Her family, eastern Counts, lost everything 8 years ago.")
    th "First out of five hundred. And they're still stepping away from her."

label s1_9:
    $ location_card("Hollustia Academy, the Great Hall", "The entrance ceremony")
    scene bg great_hall_ceremony with dissolve
    $ cue_music("ceremonial organ, slow")
    $ show_day("Year 1, Day 1")
    "The Great Hall of Hollustia is older than most noble houses. The pillars are black stone. The windows are tall and narrow and show scenes from Arthur's reign in coloured glass: Arthur crowned, Arthur at harvest, Arthur in the west with a burning forest behind him."
    "Two hundred new students stand in rows in dark academy coats. Rudiger and the other attendants stand along the back wall."
    "Above the great doors, carved deep enough to outlast us all:"
    "LET OUR KINGDOM BE EVERLASTING. LET OUR LOVE FOR HER BE IMMORTAL."
    "The Headmaster climbs to the lectern. He's an old man with a white beard and a voice like a cathedral bell."
    hm "Students of Hollustia. You have been chosen."
    hm "Not by me. Not by your fathers. By the kingdom. Aionia looked at its children and chose you, and from today you belong to it a little more than you belong to yourselves."
    hm "That is not a burden. That is the highest honour a subject can hold."
    th "It sounds like a burden."
    hm "Your teachers will be introduced in your halls. But two of them will say a word to you all, as they do every year."
    "The first is a small, white-haired woman with ink on her fingers and spectacles pushed up into her hair. She bounces onto the dais like a girl."
    pg "Good morning! I teach History and Geography, which means I teach you where things are and how they got there."
    pg "You'll hear the name Arthur von Aionia in these halls until you're sick of it. Try not to be. Every road you took to get here, every border on every map, every harvest law that fed you this winter, he drew. I only teach the map. He made it."
    "A polite ripple of laughter. Nobody seems surprised. In the south, everyone talks about Arthur like that."
    th "Nozel's grandmother prayed to him for good weather. Of course his teachers love him too."
    "The second teacher steps forward. Perhaps forty. Neat dark beard, a scholar's black robe, and a heavier build under it than any scholar I've met. His hands are folded in front of him like a priest's, and they're scarred across the knuckles like a soldier's."
    pd "I teach Diplomacy. Most of you will forget my name, and that is quite all right."
    pd "Remember your duty instead. Duty outlasts names."
    "He bows and steps back into the line. That's all."
    th "Soldier's hands, scholar's robe. Odd."
    hm "This year Hollustia also welcomes guests. Students of the Vashford Empire, here in the spirit of peace between our nations."
    "Five students in grey imperial coats stand at the end of the front row. One of them, a tall boy with sharp features and hair the colour of dark copper, looks around the hall as if he's pricing it."
    hm "Lord Ester de Makerel, son of the Duke of Makerel. Lady..."
    th "Ester de Makerel. An imperial duke's son. Father will want me to befriend him. Father can befriend him himself."
    hm "Now. All of you. As every student of Hollustia has done for six hundred years."
    "He lifts his hands. Two hundred voices rise."
    "Students" "Let our Kingdom be Everlasting. Let our Love for her be Immortal."
    menu:
        "Recite the motto with everyone":
            $ c_chapter1_9 = 1
            $ trust += 1
        "Only move your lips":
            $ c_chapter1_9 = 2
            $ trust -= 1
            $ moved_lips = True
    if c_chapter1_9 == 1:
        "My voice disappears into all the others. It's easy. It's the easiest thing I've done since I arrived."
        th "That's what frightens me about it."
    if c_chapter1_9 == 2:
        "My mouth makes the shapes. No sound comes out. Nobody notices. In a crowd of two hundred, one silence is invisible."
        th "Almost nobody."

label s1_10:
    $ location_card("The Great Hall, then the dormitory", "Late morning to night")
    scene bg great_hall_gallery with dissolve
    $ cue_music("a single high note, held")
    "Above the hall, behind a carved screen, there is a royal gallery. During the ceremony the curtains are drawn. Now, as the motto ends, they're open."
    "A boy stands at the rail."
    "He's slight, my age, in white, with a silver circlet so plain it could be mistaken for a ribbon. Pale gold hair. A soft, open face, the kind of face painters give to angels in chapel windows."
    "He's looking down at the students with an expression of complete, delighted interest, the way a child looks at a pond full of fish."
    me "{i}(whispering beside me){/i} That's him. Prince Helios. The youngest. He never comes to anything. My father says the palace barely sees him."
    "The boy's eyes travel along the rows."
    "They stop on me."
    if moved_lips:
        "He smiles. Not the polite smile of a prince at a ceremony. A small, private smile, as if he and I have just shared a joke nobody else heard."
        th "He saw. He saw me not say it."
    else:
        "He tilts his head, the way you'd look at a word on a page you hadn't expected to find there. Then he smiles, warmly, as if he's been waiting a long time to meet me."
        th "I've never seen him before in my life."
    "Then the curtains close, and he's gone."
    me "Did he... was he looking at you?"
    tr "He was looking at everyone."
    me "He was looking at you, Tristan."
    th "I shouldn't have caught his attention."
    scene bg dormitory_gate_evening with dissolve
    $ cue_sfx("gate bars, a lantern hissing")
    "The dormitories stand on the east side of the grounds, behind an iron gate with a single guard post. The guard on duty is a broad, quiet man in academy grey."
    "He checks each student's name against a list without looking up, and when he says \"Gullielmo,\" he says it as if he's filing it somewhere."
    gu "Gullielmo. East wing, third floor. Attendant sleeps in the side room."
    ru "Thank you."
    gu "Curfew at the tenth bell. Gate stays locked till dawn. Nobody goes in or out after dark without me knowing."
    th "Nobody goes in or out without him knowing. He says it like a promise. It sounds like a warning."
    scene bg dorm_room_night with dissolve
    $ cue_music("night theme, quiet")
    "My room is small, clean and very bare. A bed, a desk, a wardrobe, a window that looks across the grounds toward the dark bulk of the alchemy hall."
    "Rudiger unpacks in silence for a while. Then:"
    ru "Fifty-eighth, a prince who stares, an imperial duke's son and a first-place witch. Quite a first day, young master."
    tr "Don't call her that."
    ru "{i}(pausing){/i} No. You're right. I apologise."
    ru "Will you sleep?"
    menu:
        "\"I'll try.\"":
            $ c_chapter1_10 = 1
        "\"Probably not. Leave the candle.\"":
            $ c_chapter1_10 = 2
            $ insomnia += 1
    if c_chapter1_10 == 1:
        "I try. Somewhere after the twelfth bell, I manage."
    if c_chapter1_10 == 2:
        "Rudiger leaves the candle. I watch it burn down by half before my eyes finally close."
    scene bg forest_road_night at desaturate with dissolve
    $ cue_music("the music-box lullaby, out of tune")
    "The forest. Of course. Bare feet on cold earth."
    "But tonight, Penelope doesn't walk toward me."
    "She stands at the edge of the trees, blood running from her eyes, and she turns her head away from me, toward something I can't see. Toward the south. Toward the capital."
    pe "You found one, brother."
    pe "Count her. Count her before they do."
    $ cue_sfx("a gasp")
    scene bg dorm_room_night with dissolve
    "I wake with the candle out and my hand on my shoulder. My heartbeat won't slow down."
    "Across the grounds, a single light is burning in the alchemy hall. As I watch, it goes out."
    call chapter_end("End of Chapter 1")
    jump chapter2
