## Chapter 2 — generated from the script doc by tools/convert.py. Do not edit by hand;
## fix the script or tools/patches.py and re-run the converter.

label chapter2:
    call chapter_card("Chapter 2: Faithful Students")

label s2_1:
    $ location_card("Hollustia Academy, the dormitory and the dining hall", "The first week")
    scene bg dorm_corridor_morning with dissolve
    $ cue_music("academy daily-life theme, light woodwinds")
    $ show_day("Day 2")
    "Hollustia runs on bells."
    "The first bell at dawn wakes the dormitories. The second calls us to the dining hall. The third sends us to lectures. After that the bells come every hour until the tenth, when the dormitory gate locks and the guard begins his rounds."
    "By the third day I know them better than my own heartbeat. By the fourth, I dream in them."
    ru "{i}(holding up a sheet of paper){/i} Your timetable, young master. Mathematics, History and Geography, Diplomacy, Alchemy, Law, Swordsmanship, Riding, and something called \"Comportment\"."
    tr "What's Comportment?"
    ru "I asked. A lady in the bursar's office told me it's \"learning how to stand next to a duke without embarrassing your family\"."
    tr "I'll fail that one."
    ru "I've already written to your mother to lower her expectations."
    scene bg dorm_corridor_morning with dissolve
    "The east wing's dormitory matron is a stout woman with keys on a chain around her waist and the voice of a drill sergeant. She inspects every room each morning, and she inspects mine twice."
    "Dorm Matron" "Gullielmo. Bed made. Boots polished. Candle burned to the stub again."
    tr "I read late."
    "Dorm Matron" "You read late every night. You'll go blind, and then you'll be no use to the kingdom at all. Sleep, boy. Sleep is a duty too."
    th "Everything is a duty here."
    scene bg dining_hall_day with dissolve
    $ cue_sfx("hundreds of voices, plates, benches scraping")
    "The dining hall seats all four years at long oak tables, by year and by rank, which means by family. Ducal and princely houses at the top. Counts and marquises in the middle. Merit students at the far end, under the windows, where the draught comes in."
    "Nozel waves at me from the draughty end every morning, like a man signalling from a lifeboat."
    "On the fourth morning, a tall fourth-year with a prefect's silver badge stops at our table and clears his throat."
    "Senior Prefect" "First-years. A few words of advice, freely given."
    "Senior Prefect" "Don't be late for chapel. Don't go near the alchemy storerooms without a master present. Don't go out after the tenth bell; the gate guard has never once lost a student and he isn't going to start with you."
    "Senior Prefect" "And don't sit near the Demetive girl if you want people to sit near you."
    "He nods toward the end of the middle tables. Safrene von Demetive sits alone, with three empty places on either side of her, eating bread and reading a book propped against the salt cellar."
    menu:
        "\"Why not?\"":
            $ c_chapter2_1 = 1
            $ courage += 1
            $ notice += 1
        "Say nothing and keep eating":
            $ c_chapter2_1 = 2
            $ easy_life += 1
    if c_chapter2_1 == 1:
        "Senior Prefect" "{i}(as if explaining weather to a child){/i} The Pale Curse, Gullielmo. They burn out by fourteen. Everyone knows that. She's sixteen. Something's wrong with her, and nobody wants to be sitting next to it when it finally goes wrong."
        "Senior Prefect" "Friendly advice. Take it or don't."
        "He moves on. Across the hall, Safrene turns a page. If she heard, nothing on her face shows it."
    if c_chapter2_1 == 2:
        "I keep eating. The prefect moves on to the next table to give the same advice."
        th "Bread. Butter. The easy life. It tastes like nothing."
    scene bg dorm_corridor_evening with dissolve
    $ cue_sfx("something heavy being dragged, then lifted")
    "That evening, walking back from the library, I pass a cleaner in a grey smock moving furniture into the empty rooms at the end of the east wing."
    "He is alone. He lifts an oak wardrobe onto his shoulder as though it's a basket of laundry and carries it up the stairs without slowing."
    th "Three porters brought that wardrobe up this morning. I watched them sweat and swear at it for a quarter of an hour."
    cl "Evening, young lord. Mind the step."
    tr "You're... very strong."
    cl "{i}(a slow smile){/i} Clean living, young lord. Mind the step."
    th "With a body like that, he could be a knight captain. Why is he scrubbing floors?"
    $ note("The cleaner carried a wardrobe alone that took three porters to bring up. \"Clean living.\"")
    "At the tenth bell, the gate guard comes along the east wing with his lantern, checking every door. He doesn't knock. He just pauses outside each one, as if he's listening to who is breathing inside."

label s2_2:
    $ location_card("Hollustia Academy, the History and Geography hall", "Morning")
    scene bg geography_hall_day with dissolve
    $ cue_music("curious, plucked strings")
    $ show_day("Day 5")
    "The History and Geography hall has a map instead of a wall."
    "It covers the whole north end of the room, floor to ceiling, painted in faded blues and greens and browns: the continent, with Aionia sitting fat and golden in the middle of it."
    "The white-haired professor from the ceremony stands in front of it with a long pointer, practically vibrating."
    pg "Good morning, my darlings! Today, the world. Who can tell me how many nations share this continent?"
    "Silence. Then a voice from the back."
    sf "Four, Professor. And the Bestial Plains, which aren't a nation, only a place where nations stop."
    "Heads turn. Several students shift their chairs very slightly further from where she's sitting."
    pg "{i}(delighted){/i} Exactly right, Lady Demetive! A place where nations stop. I'm stealing that."
    "She taps the map as she speaks, and the pointer skips across a thousand miles at a time."
    pg "Here, our Aionia, the heart of the continent. To the north, beyond the forests our good northerners guard, the Vashford Empire. Large, cold, ambitious, and currently very polite to us, which is always worth watching."
    "A few of the Vashford students in the front row laugh politely. One of them, the copper-haired one, doesn't."
    pg "East, across the strait, the Kingdom of Lunaris. Ships, salt and stubbornness. South, past the vineyards, the Kingdom of Fenolia, who make the best wine in the world and will tell you so at length."
    pg "And west."
    "The pointer stops over a stretch of the map painted in dull brown and grey, crossed with dark scratches meant to look like claws."
    pg "The Bestial Plains. Monsters, mostly. Nothing grows there that wants you to live."
    pg "It wasn't always so. A thousand years ago this was the Kingdom of Escronia, and between Escronia and us lay the western woods, where the elves lived."
    pg "You all know what happened next."
    "A hundred voices answer at once, in the bored chant of children who have said it in every schoolroom of their lives."
    "Students" "The Elven Treason."
    pg "The Elven Treason! The elves opened the western border to Escronia. They burned our villages with spellcraft. And King Arthur, in his grief, marched west, ended the treason, and brought Escronia into the light of Aionia."
    pg "And as they died, the elves left us one last gift. A curse on human children. The Pale Curse. Hair the colour of their own, and a life that burns out before it can bloom."
    "Nobody looks at Safrene. Everybody is very carefully not looking at Safrene."
    th "The Pale Curse came from the elves. That's what they teach. That's what I always believed."
    th "Then why did they only burn villages, if they could curse a whole kingdom's children?"
    menu:
        "Raise your hand and ask":
            $ c_chapter2_2 = 1
            $ courage += 1
            $ notice += 1
            $ trust -= 1
        "Write the question in your notebook instead":
            $ c_chapter2_2 = 2
            $ fear += 1
        "Let it go":
            $ c_chapter2_2 = 3
            $ trust += 1
            $ easy_life += 1
    if c_chapter2_2 == 1:
        tr "Professor. If the elves had spellcraft strong enough to curse every child in Aionia for a thousand years, why did they only burn border villages? Why not the capital?"
        "The hall goes quiet. The professor blinks at me over her spectacles, and for a moment, just a moment, her bright face goes completely still."
        "Then she laughs."
        pg "Because they were cowards, Lord Gullielmo! Cowards strike where it's easy. King Arthur himself wrote that. We'll read the passage next week."
        pg "A good question, though. A very northern question. Keep asking them. Just... in my office, perhaps, rather than in front of the Vashford delegation."
        "In the front row, the copper-haired boy turns around and looks at me with open interest."
        "At the back, Safrene is looking at me too. She's frowning, as though I'm a sum that doesn't come out right."
        $ saf += 1
    if c_chapter2_2 == 2:
        "I write it down. {i}Why only villages?{/i} I underline it twice."
        "When I look up, Safrene is watching my pen from across the room. She looks away the moment I see her."
    if c_chapter2_2 == 3:
        "I let it go. The professor moves on to the vineyards of Fenolia. The hall relaxes."
        th "It's history. It's a thousand years old. It doesn't matter."
    $ note("Official history: the elves cursed human children with the Pale Curse as they died. Grey-white hair \"the colour of their own\".")

label s2_3:
    $ location_card("Hollustia Academy, the Diplomacy lecture hall", "Afternoon")
    scene bg diplomacy_hall_day with dissolve
    $ cue_music("low, measured, a little too calm")
    "The Diplomacy hall is a small, round room with tiered benches, like a theatre, and a single chair at the centre. The professor doesn't stand. He sits in the chair with his scarred hands folded and speaks so quietly that the whole room leans in to hear him."
    pd "Diplomacy is the art of making others want what the kingdom wants."
    pd "That is all it is. Everything else is etiquette."
    "He lets that sit for a while."
    pd "You will be taught many great names in this academy. Generals. Ministers. Poets. Forget most of them. Keep one."
    pd "King Arthur von Aionia did not rule this kingdom. He held it, the way a father holds a child. When the border burned, he went himself."
    pd "When the harvest failed, he fed it from his own stores. When it needed to be cruel to survive, he was cruel, and he carried that cruelty alone so that his people never had to."
    "His voice drops, softens, until it is almost tender. His eyes shine."
    pd "There has never been another like him. There never will be."
    "Around me, students take notes. Nobody looks up."
    th "The History professor loves Arthur the way a scholar loves a good book."
    th "This man loves him the way a priest loves a saint."
    $ note("The Professor of Diplomacy speaks of King Arthur with unusual reverence, like a servant speaking of his master, not a scholar of a dead king.")
    pd "Lord Gullielmo."
    "I jump. Every head in the room turns."
    pd "Your house holds the northern border. Tell me. What is the first duty of a subject?"
    menu:
        "\"To obey the kingdom.\"":
            $ c_chapter2_3 = 1
            $ trust += 1
            $ prof += 1
        "\"To protect the people the kingdom is made of.\"":
            $ c_chapter2_3 = 2
            $ courage += 1
            $ prof -= 1
        "\"To survive long enough to be useful.\"":
            $ c_chapter2_3 = 3
            $ selfishness += 1
    if c_chapter2_3 == 1:
        pd "Simple. Correct. Your father raised you well."
        "He says it warmly. It doesn't feel warm."
    if c_chapter2_3 == 2:
        pd "{i}(a long pause){/i} The people are the kingdom's hands, Lord Gullielmo. They are not its heart. A hand that thinks it is the heart becomes a fist. And fists are cut off."
        pd "A dangerous answer. A northern one. I'll remember it."
    if c_chapter2_3 == 3:
        pd "{i}(a faint smile){/i} Honest. Unflattering, but honest. Survival is a kind of duty, I suppose. Even rats survive."
    scene bg diplomacy_hall_empty with dissolve
    "After the bell, the professor calls my name again as the others file out."
    pd "A moment, Lord Gullielmo."
    "He doesn't get up. He looks at me for a long time, the way the guard looks at the dormitory doors."
    pd "The northern forest. A difficult border. Your family has paid more than most to hold it."
    pd "You lost a sister there, I believe. Ten years ago. Taken from a carriage."
    "The room goes cold. My shoulder aches."
    tr "How do you know that?"
    pd "It is my business to know the kingdom's wounds. How else can one tend them?"
    menu:
        "\"Then tend this one. What took her?\"":
            $ c_chapter2_4 = 1
            $ courage += 1
            $ notice += 1
        "\"It's in the past, Professor.\"":
            $ c_chapter2_4 = 2
            $ easy_life += 1
    if c_chapter2_4 == 1:
        pd "A monster, Lord Gullielmo. What else lives in that forest?"
        pd "Some wounds are better left closed. Opened, they only bleed again. Remember that, if you remember anything I teach you."
    if c_chapter2_4 == 2:
        pd "Good. The past is where it belongs. Leave it there, and it will leave you alone."
    "He dismisses me with a small wave of those soldier's hands."
    th "It isn't widely known. Father made sure of that. The official record says Penelope died of fever."
    th "So how does a Diplomacy professor in the capital know she was taken from a carriage?"
    $ note("The Professor of Diplomacy knew Penelope was taken from the carriage. The official record says fever.")

label s2_4:
    $ location_card("Hollustia Academy, the library", "Evening")
    scene bg library_evening with dissolve
    $ cue_music("library theme, soft piano")
    $ show_day("Day 7")
    "The library is the only place in Hollustia that doesn't run on bells."
    "It's three floors of dark wood and green-shaded lamps, with ladders on rails and a smell of dust, glue and old leather. After the dining hall, it feels like breathing out."
    "The old librarian sits at the front desk with a magnifying glass the size of a saucer. He's very small and very bent, with a fringe of white hair and eyes clouded pale blue."
    li "{i}(squinting){/i} A first-year. In the library. Of his own free will, in the first week. Are you lost, young lord?"
    tr "I'm looking for the natural histories. Northern beasts."
    li "Third floor, east wall, under the window that doesn't close. Mind the ladder; it bites."
    li "My eyes aren't what they were, so you'll have to find it yourself. Lady Demetive usually finds things for me. She brings me tea, too. Nobody else does."
    th "Safrene von Demetive, bringing tea to a half-blind librarian. The witch of the back row."
    scene bg library_third_floor_evening with dissolve
    "The third floor is empty. Or I think it is, until I reach the east wall and find someone sitting in the window seat under the window that doesn't close, a book open on his knees, his feet tucked up like a child's."
    "Pale gold hair. White coat. A plain silver circlet set on the cushion beside him, as if he took it off because it was heavy."
    "He looks up, and his whole face lights."
    he "Oh! It's you. The one from the ceremony."
    if moved_lips:
        he "The one who didn't say it."
        th "So he did see."
    tr "{i}(bowing, badly, because the ceiling slopes){/i} Your Highness."
    he "No, no, no. Please. Not up here. Up here I'm only Helios. My brothers get the titles. Luther gets \"Crown Prince\", Reil gets \"His Highness\", and I get the library. It's the best deal of the three."
    tr "Tristan von Gullielmo."
    he "The north! I know. I asked."
    tr "You asked about me?"
    he "I ask about everyone. I'm very nosy. It's my worst quality, and I have several."
    "He holds up the book on his knees. {i}A Bestiary of the Northern Forests.{/i} The exact book I came for."
    he "I think you wanted this. You can have it. I've read it four times."
    tr "Four times? Why?"
    he "I've never been north. I've never been much of anywhere. Youngest princes in my family are always sickly, you see. It's practically tradition. They keep us indoors, wrapped in blankets, in case we break."
    "He says it lightly, the way you'd mention the weather."
    he "So I read about places instead. The northern forest sounds wonderful. Dark, and old, and full of things that don't care what your name is."
    th "Wonderful."
    "I realise my hand has gone to my left shoulder."
    "Helios notices. Of course he notices. His eyes go to my hand, then to my face, very gently."
    he "You hold your shoulder like it remembers something."
    menu:
        "Tell him about the forest road":
            $ c_chapter2_5 = 1
            $ hel += 2
            $ courage += 1
        "\"An old riding accident.\"":
            $ c_chapter2_5 = 2
            $ hel += 1
            $ fear += 1
        "\"That's a strange thing to notice, Your Highness.\"":
            $ c_chapter2_5 = 3
            $ notice += 1
    if c_chapter2_5 == 1:
        "I don't know why I tell him. Maybe because nobody here knows. Maybe because he asked like he actually wanted to hear the answer."
        "I tell him about the carriage. The silence. The thing in the doorway. The claws. Penny."
        "He listens without interrupting once. When I finish, he's quiet for a long time."
        he "I'm so sorry, Tristan."
        he "She sounds like she was very brave. And very loved."
        he "It must be awful. Not knowing what happened to her. Not knowing where she went."
        "His eyes are bright and wet. Something in my chest loosens that I didn't know was tight."
        th "A prince, crying for my sister. A stranger who's known me for ten minutes."
    if c_chapter2_5 == 2:
        he "{i}(a small, knowing smile){/i} A riding accident. Of course."
        he "You don't have to tell me. But if you ever want to, I'm a very good listener. I have nothing else to do."
    if c_chapter2_5 == 3:
        he "{i}(laughing){/i} I told you. Nosy. I notice everything and understand nothing. It's a family curse."
        he "Forgive me. I don't get to talk to many people my own age. I'm out of practice."
    he "Will you come back tomorrow? I'll be here. I'm always here. You could tell me what the north is really like, and I could tell you which books in this library are lying."
    tr "Which books are lying?"
    he "{i}(cheerfully){/i} Most of them."
    $ note("Helios: \"Youngest princes in my family are always sickly. It's practically tradition.\"")

label s2_5:
    $ location_card("Hollustia Academy, the training yard, the dining hall, the cloister", "The second week")
    scene bg training_yard_day with dissolve
    $ cue_sfx("practice swords, a drill instructor shouting")
    $ cue_music("martial theme, lighter")
    $ show_day("Day 9")
    "Sword drills happen in a sand-floored yard behind the barracks, under a knight instructor with one eye and no patience."
    "Knight Instructor" "Eston! Gullielmo! Pair up. You two have already embarrassed each other once, so there's no dignity left to lose."
    if fred_bout == "threw":
        fr "{i}(raising his practice sword){/i} Properly this time, northerner. Or I'll tell everyone you're afraid of me."
        tr "I am afraid of you."
        fr "Good. Fear's honest. Now fight honestly."
    if fred_bout == "won" or fred_bout == "close":
        fr "{i}(grinning){/i} Rematch! I've been practising not dropping my shoulder. I've been practising so hard I dropped the other one instead."
    "We fight until our arms shake. Somewhere in the second hour, Fredrich stops being a stranger and starts being something like a friend."
    "He talks the whole time: about his father's vineyards, his four sisters, the time he fell off a roof trying to impress a baker's daughter, his firm belief that alchemy is a conspiracy against people with large hands."
    fr "You don't talk much, Gullielmo."
    tr "You talk enough for both of us."
    fr "That's what my sisters say. They mean it as an insult. I take it as a job."
    scene bg dining_hall_day with dissolve
    $ cue_sfx("hall noise")
    "At supper, Nozel slides onto the bench beside me, even though merit students aren't supposed to sit in the middle tables."
    "Nobody stops him. Nozel has a gift for being somewhere he isn't supposed to be with such confidence that people assume he's been invited."
    nz "Young master. Gossip. Fresh. Still warm."
    tr "Who did you steal it from?"
    nz "A laundry girl, a stable boy, and a fourth-year who owes my father money for boots. Listen."
    nz "The Vashford boy. The copper-haired one. Makerel. He's a duke's son over there, and he thinks that makes him a prince over here. He's already made two first-years cry and challenged a third-year to a duel over a chair."
    nz "And the merit students are taking bets on how long the Demetive girl lasts."
    tr "Lasts?"
    nz "Before the Pale Curse gets her. She's two years past fourteen. Nobody gets two years past fourteen. The odds are three to one she doesn't see the winter."
    "He sees my face and stops. Apparently I still can't hide my anger and disgust that well."
    nz "I didn't bet, young master. I swear on my mother's boots."
    menu:
        "\"Find out who's running the book. Tell them to stop.\"":
            $ c_chapter2_6 = 1
            $ noz += 1
            $ courage += 1
        "\"Good. Don't.\"":
            $ c_chapter2_6 = 2
        "Change the subject":
            $ c_chapter2_6 = 3
            $ easy_life += 1
    if c_chapter2_6 == 1:
        nz "{i}(slowly){/i} You want me to tell a room full of merit students to stop betting on the sickly girl because a Marquis's son doesn't like it?"
        tr "Yes."
        nz "{i}(grinning){/i} I'll make them think it was their idea. That's the merchant way."
    if c_chapter2_6 == 2:
        nz "I won't. But they'll keep at it. People bet on what scares them. Makes it feel smaller."
    if c_chapter2_6 == 3:
        nz "{i}(relieved){/i} Right. Yes. Did you know the cook here is from your father's lands? She makes northern barley bread on feast days. I'll get you some."
    scene bg cloister_evening with dissolve
    $ cue_music("quiet, a fountain")
    "In the cloister after supper, Meriel is sitting on the edge of the fountain with a book she isn't reading. She's become a sort of fixture there in the evenings, quiet and watchful as a heron."
    me "Tristan. Hello. You were in the library with the prince last night."
    tr "How do you know that?"
    me "The librarian told the cook, the cook told the laundry, the laundry told me. Sorry. It's a small academy."
    me "Did he say he was sickly?"
    tr "He said all youngest princes in his family are. A tradition."
    "Meriel goes quiet in the way she does when she's deciding whether to say something."
    me "That's... true, actually. My father copies the royal household records. Births, deaths, illnesses. He told me once, years ago, when he'd had too much wine at midwinter."
    me "He said every youngest prince for as far back as the records go was \"of delicate health\" and \"kept from court\". Every single one. For centuries."
    me "He said it was the strangest pattern in the whole archive. And then he told me never to repeat it."
    tr "And now you've repeated it."
    me "{i}(very pale){/i} Yes. Sorry. Please don't tell anyone I did."
    menu:
        "\"I won't. I promise.\"":
            $ c_chapter2_7 = 1
            $ mer += 2
        "\"Why would you tell me, then?\"":
            $ c_chapter2_7 = 2
            $ mer += 1
            $ notice += 1
    if c_chapter2_7 == 1:
        me "Thank you. You're... easier to talk to than you look. You look like you're always about to leave."
    if c_chapter2_7 == 2:
        me "{i}(thinking about it){/i} Because you looked at the prince the way my father looks at a page that doesn't add up. I thought you'd want the rest of the sum."
        $ note("Meriel: palace records show every youngest prince for centuries was \"of delicate health\" and \"kept from court\".")

label s2_6:
    $ location_card("Hollustia Academy, the courtyard", "Midday")
    scene bg courtyard_day with dissolve
    $ cue_music("tension, a single drum")
    $ show_day("Day 12")
    "The main courtyard is where everyone goes between the morning and afternoon bells. Stone benches, an old oak, a sundial nobody can read because the oak shades it."
    "Today there's a crowd. And in the middle of the crowd, two people."
    es "I asked politely, Lady Demetive."
    "Ester de Makerel stands very straight, one hand resting on the pommel of the ornamental sword imperial students are allowed to wear. He's handsome in a sharp, cold way, like a well-made knife."
    es "I offered you my company at the Harvest Festival. In Vashford, a girl of a fallen house would be grateful. Doubly so, a girl with... your condition."
    sf "Then you should have stayed in Vashford, Lord Makerel."
    "She says it quietly, without heat, with her book still held against her chest."
    es "You're refusing me. In front of all these people."
    sf "You asked me in front of all these people. I thought you wanted an audience."
    "Somebody in the crowd laughs. Ester's face goes from pale to red."
    es "You will regret this. I promise you that."
    menu:
        "Step between them":
            $ c_chapter2_8 = 1
            $ saf += 1
            $ courage += 1
            $ ester = "hostile"
        "Call a prefect":
            $ c_chapter2_8 = 2
            $ saf += 1
            $ notice -= 1
        "Stay back and watch":
            $ c_chapter2_8 = 3
            $ easy_life += 1
            $ fear += 1
    if c_chapter2_8 == 1:
        tr "The lady answered you, Makerel. Twice now, by my count."
        "Ester turns. He looks me up and down, from my plain northern boots to my crooked collar."
        es "The Marquis's boy. The one who asks the professor clever questions."
        es "Do you know what we do in Vashford to people who interfere in other men's business?"
        tr "Invite them to festivals, apparently."
        "More laughter. Ester's hand tightens on his pommel. For a second I think he's going to draw."
        "Then he lets go, very deliberately, one finger at a time."
        es "I'll remember your face, Gullielmo."
        "He walks away. The crowd parts for him the same way it parts for Safrene, but for very different reasons."
    if c_chapter2_8 == 2:
        "I catch the arm of a passing prefect. By the time he pushes through the crowd, Ester has already turned on his heel, but the prefect's presence is enough to make him leave without another word."
        "Senior Prefect" "{i}(to me, under his breath){/i} You realise you just saved the Demetive girl from embarrassment, and now everyone will say you did it."
        tr "Let them say it."
    if c_chapter2_8 == 3:
        "I stay at the edge of the crowd. Ester leaves, red to the ears. Safrene watches him go, then turns, and catches me watching her from the edge of the crowd, safely out of the way."
        "She doesn't say anything. She doesn't need to."
    "The crowd drifts away, disappointed there was no duel. Safrene and I are left standing by the oak."
    sf "Go on, then. Stare. The Pale Curse girl. Everyone does."
    tr "My sister had hair like yours."
    "Something in her face gives way. Just for a second."
    sf "Had?"
    tr "She was taken when we were small. Monsters, on the forest road. She was five."
    sf "{i}(quietly){/i} Five. Before the curse even had a chance."
    sf "I'm sorry. Truly."
    tr "Don't be, Lady Demetive."
    sf "Safrene. Not \"Lady Demetive\". There's no Demetive left to be a lady of."
    if saf_seen:
        sf "You looked at me in the examination hall. Twice. I thought you were going to be like the others."
        tr "And?"
        sf "I haven't decided yet."

label s2_7:
    $ location_card("Hollustia Academy, the library, then the librarian's desk", "Afternoon")
    scene bg library_day with dissolve
    $ cue_music("Safrene's theme, a slow, plain melody on a single violin")
    $ show_day("Day 14")
    "I find her in the library two days later, at the long table on the second floor that nobody else uses because the light is bad."
    "She has six books open at once and is writing notes in a hand so small it looks like stitching."
    sf "You found me. Most people only find me when they want someone to whisper about."
    tr "I wanted the natural histories. The prince has the one I need."
    sf "{i}(not looking up){/i} The prince has every book in this library at one time or another. He reads them and puts them back in the wrong places. I think he does it on purpose."
    menu:
        "Sit down across from her":
            $ c_chapter2_9 = 1
            $ saf += 1
        "Ask what she's studying":
            $ c_chapter2_9 = 2
            $ saf += 1
            $ notice += 1
    if c_chapter2_9 == 1:
        "I sit. She glances up, surprised, then goes back to her notes. Neither of us says anything for nearly a quarter of an hour."
        "It's the most comfortable silence I've had since I left home."
    if c_chapter2_9 == 2:
        sf "Tax records. The eastern counties. Seventy years of them."
        tr "For fun?"
        sf "{i}(the ghost of a smile){/i} For revenge, possibly. I haven't decided."
    sf "Can I tell you something odd? About my family?"
    tr "You can tell me anything odd you like. I'm from the north. Everything there is odd."
    sf "We were Counts on the eastern coast. Fishing towns, salt pans, a harbour. Not rich, but not poor."
    sf "Our county lost children every year. A fisherman's daughter. A salt-boiler's son. A baker's twins. People said the sea took them, or slavers from Lunaris."
    sf "But most of them had hair like mine. My mother used to count them. She kept a little book. Every name, every year."
    th "She kept a little book. Every name."
    th "Count her, brother. Count her before they do."
    sf "Then, eight years ago, came debts nobody remembered taking. Loans in my grandfather's name, from banks in the capital, with his seal on them. My grandfather had been dead for twelve years."
    sf "The crown called the debts in. They took the harbour, the salt pans, the house. Then the title. My father drank himself to death within a year."
    tr "And your mother?"
    sf "She spent everything we had left on guards."
    sf "Not for the house. For me. Two old soldiers who'd served my grandfather. They never left me alone. Not for a night. Not for an hour. She said, \"They will not take this one.\""
    tr "They?"
    sf "She never said who. The curse, I thought, when I was little. As if guards could stop a curse."
    "She turns a page in one of the tax records without looking at it."
    sf "Children with my hair die by twelve. Fourteen if they're lucky. Everybody knows that. I'm sixteen."
    sf "My mother died last winter. The guards were dismissed at the academy gate, because students can't bring armed men past it. And for the first time in my whole life, I'm alone at night."
    sf "I keep waiting to feel sick. To start burning out, the way they say we do. I don't. I've never been ill a day in my life."
    sf "So either I'm the luckiest girl in Aionia. Or the Pale Curse isn't what everybody says it is."
    $ note("Safrene: children vanished from Demetive lands every year, most with grey-white hair. Her mother kept a book of their names.")
    $ note("Safrene is sixteen and has never been ill. Her mother paid guards who never left her alone. \"They will not take this one.\" The guards were dismissed at the academy gate.")
    menu:
        "\"My sister never got sick either. Not once.\"":
            $ c_chapter2_10 = 1
            $ saf += 2
        "\"Maybe you're just lucky.\"":
            $ c_chapter2_10 = 2
            $ easy_life += 1
        "\"What happened to your mother's book?\"":
            $ c_chapter2_10 = 3
            $ notice += 1
            $ courage += 1
    if c_chapter2_10 == 1:
        "She looks up properly, for the first time."
        sf "Not once?"
        tr "She was the healthiest child in the north. She climbed everything. She ate everything. My mother said she had the constitution of a mule."
        sf "{i}(very quietly){/i} Then why do we all believe it?"
    if c_chapter2_10 == 2:
        sf "{i}(looking down){/i} Yes. Maybe."
        th "She doesn't believe that. Neither do I."
    if c_chapter2_10 == 3:
        sf "I have it. It's in my trunk. I've never let anyone see it."
        sf "One day, maybe. When I understand what it means."
    scene bg library_front_desk_day with dissolve
    "On our way out, she stops at the front desk and sets a cup of tea by the librarian's elbow without a word."
    li "{i}(squinting up){/i} Lady Demetive. You'll make an old man soft."
    sf "You were soft already, Master Librarian."
    li "{i}(laughing, wheezing){/i} And who's this? The northern boy. Good. She needs friends who don't flinch."
    th "Friends. Is that what this is?"
    "Before we part, she glances at the margin of my notebook."
    sf "What are those? They look like bird tracks."
    tr "Forest-tribe runes. The northern trappers use them. Felix taught me, for passing notes in chapel."
    sf "Show me."
    "I write out the alphabet for her. She copies it once, reads my margin back to me without a single mistake, and smiles."
    sf "Useful. A script nobody here can read."
    $ note("I taught Safrene the northern forest-tribe runes. She learned them in minutes.")

label s2_8:
    $ location_card("Hollustia Academy, around the grounds", "The free-time week")
    scene bg academy_grounds_afternoon with dissolve
    $ cue_music("daily-life theme")
    $ show_day("Day 15 to Day 21")
    "The academy gives first-years three free afternoons a week. Three afternoons to spend however I like."
    th "I should spend them well. Or I should spend them hiding in my room. I genuinely can't tell which."
    $ inv_chapter2_11 = set()
    while len(inv_chapter2_11) < 3:
        menu:
            "The library with Safrene" if "1" not in inv_chapter2_11:
                $ inv_chapter2_11.add("1")
                $ saf += 1
                scene bg library_day with dissolve
                "We don't talk much. She reads her tax records. I read the bestiary Helios gave back to me. Every now and then she slides a page across the table with a name circled on it, and I write it in my notebook without asking why."
                sf "{i}(at the end of the afternoon){/i} You're very easy to be quiet with, Tristan."
                tr "I've had a lot of practice."
                sf "So have I. It's nicer with two."
            "The window seat with Helios" if "2" not in inv_chapter2_11:
                $ inv_chapter2_11.add("2")
                $ hel += 1
                scene bg library_third_floor_day with dissolve
                "Helios is in the window seat, as always. He makes me tell him about the north: the frozen lakes, the wolves, the watchtowers, the winter festival where the whole village burns a straw bear."
                he "You burn a bear?"
                tr "A straw bear. For luck."
                he "{i}(delighted){/i} That's horrible. I love it."
                "He asks about everything. My father. My mother. Felix. Rudiger. The manor. Which road we take to the capital, and why we never take the forest road anymore."
                th "He listens so well that it's only on the walk back that I realise he barely said a word about himself."
                if hel >= 3:
                    "Helios gives Tristan a small silver bookmark shaped like a leaf. \"So you'll come back for the next book.\""
            "The training yard with Fredrich" if "3" not in inv_chapter2_11:
                $ inv_chapter2_11.add("3")
                $ fri += 1
                scene bg training_yard_afternoon with dissolve
                fr "I've had an idea. You teach me to think, and I'll teach you to stop thinking."
                tr "That sounds like a bad trade for both of us."
                fr "The best trades always are. Ask Nozel."
                "We spar until sunset. Somewhere in the third bout, I step inside his swing without thinking about it, and land a clean touch on his ribs."
                fr "{i}(winded, delighted){/i} There! That! You stopped thinking! How did it feel?"
                tr "Terrifying."
                fr "Good. That's what being good at something feels like."
                $ courage += 1
            "The town with Nozel and Meriel" if "4" not in inv_chapter2_11:
                $ inv_chapter2_11.add("4")
                $ noz += 1
                $ mer += 1
                scene bg capital_market_day with dissolve
                $ cue_sfx("a market, bells, gulls")
                "Nozel drags us both into the lower city, where he knows a bootmaker, a pie seller and a man who sells \"genuine Vashford pocket watches\" out of a barrel."
                "Meriel buys a pie and eats it in tiny, precise bites, watching everyone in the square."
                me "{i}(quietly, to me){/i} There. On the chapel steps. The woman in grey."
                "An old woman kneels in front of a small Arthur chapel, holding a lock of hair tied with string. Grey-white hair."
                me "She comes every week, the pie seller says. Her daughter died of the curse at eleven. She prays to King Arthur to keep the rest of her grandchildren safe."
                th "She prays to Arthur. To protect them from the curse the elves left."
                nz "{i}(cheerfully, mouth full){/i} Grim, you two. You're both grim. Have a pie."
            "Tea with Laviene" if "5" not in inv_chapter2_11:
                $ inv_chapter2_11.add("5")
                $ lav += 1
                scene bg grahamfell_parlour_day with dissolve
                "The Grahamfell family keeps a private parlour in the academy's west wing, with real silver and a maid who curtsies. Laviene pours the tea herself."
                lv "You came. I half thought you'd send Rudiger with an excuse."
                tr "I considered it."
                lv "{i}(a small laugh){/i} Honest, at least."
                "We talk about the winter balls, the year her cousin fell into the punch bowl, the year I hid in the cloakroom for the whole evening and she found me there and sat with me without saying anything."
                lv "I've never told anyone that."
                tr "That you sat with me?"
                lv "That I looked for you."
            "Stay in your room and sleep" if "6" not in inv_chapter2_11:
                $ inv_chapter2_11.add("6")
                $ easy_life += 1
                $ insomnia -= 1
                scene bg dorm_room_day with dissolve
                "I close the shutters and lie on my bed in the middle of the afternoon, and for once, for a whole two hours, I sleep without dreaming."
                ru "{i}(when I wake){/i} Three hours, young master. Without shouting. I nearly sent for a priest."
                th "It's the best afternoon I've had in weeks. That frightens me a little."

label s2_9:
    $ location_card("Hollustia Academy, the Grahamfell parlour", "Evening")
    scene bg grahamfell_parlour_evening with dissolve
    $ cue_music("tension, strings, a harpsichord")
    $ show_day("Day 22")
    "Laviene sends for me after supper. Not a request. A maid with a card and the Grahamfell crest."
    "She's standing by the window when I come in. She doesn't sit. She doesn't pour tea."
    lv "You've been spending your afternoons with the Demetive girl."
    tr "Some of them."
    lv "The whole academy has noticed. My cousin wrote to me. My cousin. From the south. Do you know what people are saying?"
    tr "I imagine they're saying I'm spending my afternoons with Safrene."
    lv "They're saying the Gullielmo heir has taken up with a cursed girl from a ruined house. A girl who should have died two years ago."
    if lav >= 3:
        "Her voice cracks, just slightly, on the last word."
        lv "I'm not saying it to be cruel, Tristan. I'm saying it because nobody else will say it to your face."
    lv "She has no family. No money. No future. Even if the curse doesn't take her this winter, it will take her soon. And when it does, everyone will remember that you were standing next to her."
    lv "People with her hair don't just die. They disappear. Off to some sanatorium, or a convent, or home to grieve. One day they're there, the next they've \"withdrawn\". It's practically expected."
    th "Practically expected. Withdrawn? Disappear? I don't feel good about this in the slightest."
    lv "I'm only looking out for you. Someone has to."
    menu:
        "\"I know you are. But she's my friend.\"":
            $ c_chapter2_12 = 1
            $ lav += 1
            $ saf += 1
        "\"Who I spend time with isn't your business, Laviene.\"":
            $ c_chapter2_12 = 2
            $ lav -= 2
        "\"You're right. I'll be more careful.\"":
            $ c_chapter2_12 = 3
            $ lav += 1
            $ saf -= 1
            $ easy_life += 1
    if c_chapter2_12 == 1:
        lv "{i}(turning away from the window){/i} Your friend."
        lv "Fine. Then be her friend. But don't expect me to be."
        "She's quiet for a moment."
        lv "And Tristan. If anyone starts asking questions about you because of her, come to me. Before you go to anyone else. Promise me."
        tr "I promise."
    if c_chapter2_12 == 2:
        "The colour leaves her face. For a second she looks exactly like the girl who found me in the cloakroom, and then she looks like someone else entirely."
        lv "No. I suppose it isn't."
        lv "Goodnight, Lord Gullielmo."
    if c_chapter2_12 == 3:
        lv "{i}(relieved, almost smiling){/i} Thank you. That's all I wanted."
        th "It's not all she wanted. I can see that. I just don't know what the rest is."
        th "And I've just promised to be careful around the only person in this academy who's ever told me the truth about herself."
    "Walking back to the east wing, I pass the dormitory gate. The guard is on duty, lantern lit."
    "He's watching Safrene's window. Second floor, west wing, the one with the candle that never goes out before midnight."
    "When he sees me, he looks away. Not quickly. Just calmly, the way a man looks away from something he's already counted."

label s2_10:
    $ location_card("Hollustia Academy, the Harvest Festival", "Night")
    scene bg festival_courtyard_night with dissolve
    $ cue_music("festival theme, fiddles and drums")
    $ cue_sfx("laughter, music, fireworks far off over the city")
    $ show_day("Day 30")
    "For one night a year, Hollustia forgets to be Hollustia."
    "Lanterns hang from every arch, paper ones in red and gold. The great hall doors stand open, and music spills out across the courtyard."
    "There are tables of roast chestnuts, honey cakes, and a cider the prefects are pretending is weaker than it is. Nobody recites the motto. Nobody rings a bell."
    "Nozel has somehow ended up running a lantern stall."
    nz "Young master! Lanterns! Write a wish on it and it goes up to King Arthur! Two coppers, or one if you're a friend, or three if you're Makerel."
    tr "Where did you get all these?"
    nz "{i}(winking){/i} A merchant never says. Write a wish."
    menu:
        "Write \"Let Penny be at peace.\"":
            $ c_chapter2_13 = 1
            $ fear += 1
        "Write \"Let me sleep through one night.\"":
            $ c_chapter2_13 = 2
            $ easy_life += 1
        "Write nothing and pay anyway":
            $ c_chapter2_13 = 3
            $ noz += 1
    if c_chapter2_13 == 1:
        "I write it very small, in the corner of the paper. Nozel reads it upside down, and for once in his life says nothing at all. He just squeezes my arm."
    if c_chapter2_13 == 2:
        nz "{i}(reading it){/i} Young master. That's the saddest wish I've sold all night. And I sold one to a fourth-year who wished to pass Law."
    if c_chapter2_13 == 3:
        nz "A man with no wishes. That's either very wise or very dangerous. Here, have a chestnut."
    "Fredrich is losing an arm-wrestling contest to a farrier's daughter from the merit list, very loudly. Meriel is sitting on the cloister wall, watching everything, a honey cake untouched in her lap."
    me "{i}(as I pass){/i} The prince is here."
    tr "Helios? He never comes to anything."
    me "He came to this."
    scene bg festival_great_hall_night with dissolve
    "Helios is standing by the great hall doors in a white festival coat, with a cup of cider he isn't drinking. Students keep stopping to bow, and he keeps telling them not to, and they keep doing it anyway."
    "When he sees me, his face lights up exactly as it did in the library."
    he "Tristan! I came! Isn't it awful? There are so many people. I love it."
    tr "I thought you didn't go out."
    he "I don't. But it's the Harvest. Everyone should see one Harvest at Hollustia before they die."
    "His eyes drift past me, across the courtyard."
    "Safrene is standing under the old oak, alone, in a plain grey dress with a pale blue ribbon in her hair. For once, she isn't holding a book. She's watching the dancers with an expression I've never seen on her before. Something almost like hope."
    he "Lady Demetive looks very well tonight."
    he "Go on. You've been looking at her since you came out of the dormitory. I won't tell anyone."
    menu:
        "Ask Safrene to dance":
            $ c_chapter2_14 = 1
            $ saf += 2
            $ courage += 1
            $ danced = "safrene"
        "Ask Laviene to dance":
            $ c_chapter2_14 = 2
            $ lav += 2
            $ saf -= 1
            $ danced = "laviene"
        "Stay and talk with Helios":
            $ c_chapter2_14 = 3
            $ hel += 1
            $ easy_life += 1
            $ danced = "helios"
    if c_chapter2_14 == 1:
        scene bg festival_courtyard_night with dissolve
        $ cue_music("a slow dance, Safrene's theme woven in")
        tr "Safrene. Would you... dance?"
        "She looks at me as if I've spoken in Lunarian."
        sf "In front of everyone?"
        tr "I'm very bad at it. Laviene once said my dancing looked like someone falling down stairs."
        sf "{i}(the first real laugh I've ever heard from her){/i} Then I suppose I'll have to catch you."
        "We dance. I'm terrible. She's patient. Around us, people stare and whisper, and for three whole minutes I don't care."
        "Across the courtyard, Laviene watches from the steps of the great hall. Her face is perfectly still."
    if c_chapter2_14 == 2:
        $ cue_music("a bright, formal dance")
        "Laviene is surprised, then pleased, then very careful not to look pleased. She dances well. I dance badly. She doesn't mention stairs."
        lv "{i}(quietly, as we turn){/i} Thank you, Tristan. For choosing correctly."
        "Over her shoulder, I see Safrene under the oak, watching the dancers. Then she looks away, and takes out her book after all."
    if c_chapter2_14 == 3:
        he "{i}(delighted){/i} You'd rather talk to me? Nobody ever chooses to talk to me. They only do it because they have to."
        "We stand by the doors and he tells me which of the teachers are secretly in love with each other, which prefects cheat at cards, and which window in the east wing has a loose latch."
        he "You should know these things. Knowing things is the only kind of power that doesn't need a sword."
    scene bg festival_oak_night with dissolve
    $ cue_music("quieter, the festival far away")
    "Near midnight, Safrene finds me by the old oak."
    sf "There you are."
    "She's holding something against her chest. Not a book this time. A small leather notebook, worn soft at the corners."
    sf "My mother's book. The names."
    sf "I've been going through the tax records against it. Every year a child vanished, the county paid a little more tax to the crown. Not much. A \"curse levy\". A few silver for each child."
    sf "As if someone was paying for them."
    tr "Paying who?"
    sf "I don't know yet. And the loans that ruined us, the ones in my grandfather's name. The seal on them wasn't a bank's. I've seen it before. I think I know whose it is."
    sf "I'll tell you after the festival. When I'm sure. I don't want to say it out loud until I'm sure."
    if saf >= 5:
        "She hesitates. Then she reaches out and touches my sleeve, very lightly, just above the scar."
        sf "Now I know why we were ruined, Tristan. Or I almost do. And you're the only person I've wanted to tell."
    sf "Thank you. For not looking away. Everyone looks away."
    "The first drops of rain hit the lanterns. People shriek and laugh and run for the great hall."
    sf "I should go back before it gets worse."
    menu:
        "\"Let me walk you to your dormitory.\"":
            $ c_chapter2_15 = 1
            $ courage += 1
        "\"Go. I'll see you at breakfast.\"":
            $ c_chapter2_15 = 2
            $ easy_life += 1
    if c_chapter2_15 == 1:
        "We walk together through the rain to the dormitory gate. The guard is on duty, lantern hissing."
        gu "West wing, Lady Demetive. In you go."
        gu "{i}(stepping in front of me){/i} East wing is the other way, Gullielmo. Boys don't pass this gate after the tenth bell. You know that."
        tr "I only wanted to see her to the door."
        gu "I'll see her to the door. That's my duty. Yours is to be in bed."
        "Safrene looks back at me from the other side of the gate. Rain is running down her face, and the pale blue ribbon is dark with it."
        sf "Goodnight, Tristan."
        "The gate closes."
    if c_chapter2_15 == 2:
        sf "Breakfast. Bring the bestiary. I want to see the drawing of the thing with too many legs."
        "She walks away through the rain toward the dormitory, her ribbon dark and wet against her hair. At the gate, the guard nods to her as she passes."
        th "I should have walked her back. I'll think that every day for a long time."
    $ note("Festival night. Safrene wore a pale blue ribbon. It rained after midnight, and she walked back through the rain.")
    $ note("Safrene: a \"curse levy\" paid to the crown for each vanished child. The seal on her family's ruinous loans wasn't a bank's. She thinks she knows whose it is.")

label s2_11:
    $ location_card("Hollustia Academy, Tristan's room, then the classroom", "Night to morning")
    scene bg dorm_room_night with dissolve
    $ cue_sfx("heavy rain")
    "The rain doesn't stop all night."
    "I lie awake listening to it. At some point after the second bell, I hear something under the rain. Not a scream. Not a footstep. A howl, very far away, thin and gone almost before it starts."
    th "Monsters don't choose. That one chose."
    th "The sound it made. That howl."
    "I tell myself it's the rain. I count the beams until I fall asleep."
    scene bg forest_road_night at desaturate with dissolve
    $ cue_music("the music-box lullaby, out of tune")
    "Penelope is standing at the edge of the trees again. Blood runs from her eyes. She doesn't look at me."
    "She's counting."
    pe "Thirty-five. Thirty-six."
    pe "Thirty-seven."
    pe "{i}(turning, finally, to look at me){/i} You were too slow, brother. Again."
    scene bg classroom_morning with dissolve
    $ cue_sfx("chairs, chatter, rain on the windows")
    $ cue_music("none")
    $ show_day("Day 31")
    "The morning after the festival, Safrene's seat at the back of the History and Geography hall is empty."
    "The professor calls the register. When she reaches \"Demetive\", she pauses, looks at the empty chair, and moves on to the next name without comment."
    "By noon, nobody is pretending not to notice."
    "At the library desk, a cup of yesterday's tea sits cold by the librarian's elbow."
    li "{i}(squinting at me){/i} Northern boy. Where's my tea girl? She's never late."
    th "She's never late."
    call chapter_end("End of Chapter 2")
    jump chapter3
