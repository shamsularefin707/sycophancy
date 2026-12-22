## Prologue — HAND-BUILT. tools/convert.py leaves this file alone.
## The words are the script doc's (source/pro.md); the staging, sound and
## camera work are written here. Art and sound are defined in cinematic.rpy,
## the glitch effect in glitch_shader.rpy.

label prologue:
    call chapter_card("Prologue: The Forest Road")

################################################################################
## P.1 — The forest road. Bgm, hooves, insects; the carriage; Penny, Mother.
################################################################################

label pro_1:
    window hide
    scene black
    $ speaking = None
    show screen cinema
    play music pro_forest_bgm fadein 4.0
    play hooves pro_hooves fadein 3.0
    play insects pro_insects fadein 6.0

    ## Establishing shot: the empty road, then the carriage fades into it.
    show bg pro_forest_road at cam_establish
    with longdissolve
    $ location_card("The northern monster forest", "Dusk, ten years ago")
    pause 4.0
    show bg pro_forest_carriage at cam_drift
    with Dissolve(5.0)
    pause 1.5
    window show

    "The road through the forest is barely wider than the carriage. Roots as thick as a man's arm cross it, and every jolt rocks us on our seats. The trees lean in on both sides, black against the last of the light."
    "For a six-year-old, counting trees is a fine sport."

    ## Inside the carriage for the conversation.
    show bg pro_carriage_inside at cam_inside
    with Dissolve(1.5)

    ## Two on screen at a time: Tristan and Penny first.
    show tristan silhouette at cine_pos(0.27, 0.56), focus("tristan")
    show penny smug at cine_pos(0.72, 0.56), focus("penny"), breathe
    with dissolve
    pe "Thirty-one. Thirty-two. Brother, you skipped one."
    tr "I did not."
    show penny pouting
    pe "You did. The crooked one. It had a face."
    tr "Trees don't have faces, Penny."
    show penny smiling
    pe "That one did. It was smiling."
    show penny neutral
    "Penelope is five. Her hair is the colour of frost on a window, grey-white, and it falls into her eyes no matter how many ribbons Mother ties in it. People in the villages stare at her hair. Mother says to let them stare, because staring is free and manners are not."

    ## Mother comes in: Tristan steps out, Penny on the left, Mother on the
    ## right, looking out of the window.
    hide tristan
    hide penny
    show penny neutral at cine_pos(0.27, 0.56), focus("penny"), breathe
    show mother motherly at cine_pos(0.74, 0.56), focus("mother")
    with Dissolve(0.8)
    "Mother sits across from us, watching the trees slide past the window."
    mo "Both of you, lower your voices. Your uncle's men are listening for things that aren't trees."
    show penny smug
    pe "Like the crooked one."
    ## Mother turns to Penny (mirrored sprite, facing her).
    show mother genuine_turned
    with Dissolve(0.5)
    mo "{i}(turning to look at her, with a tired smile){/i} Like the crooked one."

    show penny neutral
    "I press my face to the window. Outside, a rider in grey steel keeps pace with the carriage. Uncle Felix, Father's knight commander. He isn't really my uncle. He's better than an uncle. He taught me how to hold a wooden sword without dropping it on my foot."
    play sound pro_window_knock
    "He sees my face on the glass and knocks twice on the frame with his gauntlet."
    fx "{i}(through the glass){/i} Eyes front, little lord. Count the trees for me."
    tr "Penny says one has a face."
    show penny smug
    fx "Then tell Penny to count that one twice. Two more nights, and we're out of this forest. Your father will have a fire waiting at the manor."
    show penny neutral
    show mother motherly_turned
    tr "Father isn't coming?"
    fx "Your father is holding the border fort, so that nobody else's father has to. You'll see him at home."
    "He rides ahead. The wheels rattle on. Penelope leans against my shoulder, warm and heavy, and in less than a minute she is asleep, still murmuring numbers."
    pe "{i}(sleepily){/i} Thirty-three..."

    window hide
    hide penny
    hide mother
    hide tristan
    with slowdissolve
    pause 1.0

################################################################################
## P.2 — The quiet, the attack, the monster, Penny taken.
################################################################################

label pro_2:
    ## The music and the loops all stop. Only the quiet is left.
    stop music fadeout 3.0
    stop hooves fadeout 3.0
    stop insects fadeout 3.0
    $ speaking = None
    show bg pro_forest_carriage_night at cam_dread
    with slowdissolve
    $ location_card("The northern monster forest", "Night")
    pause 2.0
    window show

    "I notice the quiet first."
    "The forest has been noisy for two days. Insects, owls, the creak of branches. Now there is nothing at all, as if the whole wood is holding its breath."
    mo "Felix?"
    "No answer. Then the horses scream."

    window hide
    play sound pro_horse_screech
    with side_shake
    with heavy_shake
    ## The lamps go out.
    show bg pro_carriage_inside_night at cam_inside
    with Dissolve(0.2)
    pause 0.8
    window show
    "The carriage tips, slams back down. The lamp in the window gutters and goes out. Outside, men are shouting, Felix's voice above all of them."
    fx "Form up on the carriage! On the carriage! Shields!"

    ## The roar, then the hit. On the hit, the screen goes blank.
    window hide
    play sfx2 pro_monster_roar
    with side_shake
    pause 1.6
    play sound pro_carriage_hit
    scene black
    with heavy_shake
    pause 0.8
    window show

    "Something hits the side of the carriage so hard the wood splits beside my head. Mother grabs both of us and pulls us to the floor."
    mo "Stay down. Stay down, both of you, whatever you hear."
    "The door tears away. Not opened. Torn, hinges and all, and thrown into the dark."

    ## The monster, from afar. Background out of focus.
    window hide
    show bg pro_forest_night at cam_blur_far
    show moon_glow at glow_far
    show monster at monster_far
    with Dissolve(1.5)
    pause 1.5
    window show
    "Through the gap, far down the road, something stands between the trees."

    ## The monster, close. Blood across the lens.
    window hide
    play sfx2 pro_monster_roar
    scene bg pro_forest_night at cam_blur_close
    show moon_glow at glow_close
    show monster at monster_close
    show blood_spray at blood_burst(1.6, 0.8)
    with heavy_shake
    pause 1.2
    window show
    "Then it is at the door. I never see it cross the road. It is too tall to fit in the doorway, so it bends, and it throws back its head and howls. The sound goes through the wood and through my teeth."
    "It's nothing from Felix's bestiary. Against the moonlight it is only a shape, ridged like bark, with too many limbs, all bending in the wrong places."

    menu:
        "Shield Penelope with your body":
            $ c_prologue_1 = 1
            $ courage += 1
        "Freeze in Mother's arms":
            $ c_prologue_1 = 2
            $ fear += 1
            $ selfishness += 1

    "It reaches in. Whatever I meant to do, my body is already in its way."

    ## The claw.
    window hide
    play sound pro_carriage_hit
    show claw_scratch at blood_burst(0.6, 1.0) zorder 30
    show blood_slash at blood_burst(1.8, 0.95) zorder 31
    with redflash
    show blood_splat at blood_stay(0.4) zorder 29
    with heavy_shake
    pause 0.6
    window show
    "Pain. Hot and wide, across my shoulder and down my back, like someone poured fire into me. I hit the far wall of the carriage. I can't breathe. I can't find the floor."
    "The thing doesn't even look at me. It looks past me, the way a man looks past a fly."
    "It looks at Penelope."

    ## Penny taken. First the shaded drawing, then the flat one, while
    ## Tristan's sight goes.
    window hide
    scene bg pro_forest_night at cam_blur_close
    show penny taken_shaded at taken_pos
    show blood_splat at blood_stay(0.2) zorder 29
    with dissolve
    camera at vision_blur(0, 2, 0.0, 0.05)
    window show
    pe "Brother?"
    camera at vision_blur(2, 4, 0.05, 0.12)
    "It lifts her the way Mother lifts a teacup. Gently. As if it knows exactly what it came for, and exactly how much it's allowed to break."
    show penny taken_flat
    with Dissolve(0.8)
    camera at vision_blur(4, 7, 0.12, 0.22)
    mo "NO! Penelope! PENELOPE!"
    camera at vision_blur(7, 11, 0.22, 0.35)
    tr "Penny..."
    camera at vision_blur(11, 18, 0.35, 0.55)
    "The world goes soft at the edges. My hand is reaching. My hand is always reaching, in every version of this memory. It never reaches far enough."

    window hide
    scene black
    with Dissolve(2.0)
    camera
    pause 1.0
    window show

    fx "Get away from them!"
    play sfx2 pro_monster_roar
    "Uncle Felix comes through the broken door with his sword already moving. Something black sprays across the seats. The thing howls again, and then it is gone into the trees, and so is my sister."
    "Felix drops to his knees beside me and presses both hands against my shoulder."
    fx "Stay with me, little lord. Look at me. Look at my face. You're going to live, do you hear me? You're going to live."
    th "Why? Why did it leave me?"
    th "It was right there. I was right there. It hit me like I was in the way, and then it took her."
    th "Why her and not me?"

################################################################################
## P.3 — The nightmare. Slowed lullaby, glitch on everything.
################################################################################

label pro_3:
    window hide
    $ speaking = None
    scene black
    play music pro_lullaby_slowed fadein 3.0
    show bg pro_forest_nightmare at cam_nightmare, glitch("subtle", "ghost", "thin")
    with longdissolve
    $ location_card("The northern monster forest", "Night (the nightmare)")
    pause 1.5
    window show

    th "This part? Did this happen? What happened again?"
    "The forest is silent again. Felix is gone. Mother is gone. The carriage is gone. There is only the road, and me, six years old and bleeding, and the trees."
    "Something is walking out of the woods."
    "Small footsteps. Little shoes on cold earth."

    ## Penny, whole and ordinary, standing in the trees.
    show nightmare_penny full at dream_far, glitch("subtle", "classic", "thick")
    with Dissolve(2.0)
    ## Tristan sees her: his heart starts to pound.
    $ renpy.music.set_volume(0.55, delay=0, channel="heart")
    play heart pro_heartbeat fadein 2.0
    pe "Thirty-four. Thirty-five."
    "She steps into the moonlight, and she looks exactly as she did when it took her. The same red dress. The same ribbon in her grey-white hair. Not a scratch on her. Not a speck of mud on her shoes."
    "She lifts her head."
    "She smiles at me. Then the blood starts."

    ## The forest blurs away; her eyes are bleeding and she is smiling.
    window hide
    show bg pro_forest_nightmare at cam_nightmare_blur, glitch("normal", "ghost", "thin")
    show nightmare_penny bleed_smile at dream_mid, glitch_hit("extreme", "classic", "huge", duration=0.5)
    with Dissolve(0.35)
    pause 0.6
    show nightmare_penny bleed_smile at dream_hold, glitch("normal", "classic", "thick")
    $ renpy.music.set_volume(0.8, delay=1.5, channel="heart")
    $ renpy.music.set_volume(0.6, delay=0, channel="breath")
    play breath pro_heavy_breathing fadein 1.5
    window show
    "It runs from her eyes. Not tears. Blood. It runs down her cheeks in two thin lines and drips from her chin, and she doesn't wipe it away. She doesn't seem to notice it at all."
    pe "Brother. You skipped one."
    tr "Penny, I'm sorry, I'm so sorry, I tried, I..."

    pe "It should have been you, not me."

    ## The smile goes; she comes closer.
    show nightmare_penny bleed_angry at dream_hold, glitch("normal", "classic", "thin")
    with Dissolve(0.25)
    show nightmare_penny bleed_angry at dream_near, glitch("normal", "classic", "thick")
    $ renpy.music.set_volume(1.0, delay=2.0, channel="heart")
    $ renpy.music.set_volume(0.85, delay=2.0, channel="breath")
    "The smile is gone. She walks closer. Every step, the blood runs faster."
    pe "It was right there. It hit you. Why didn't it take you?"
    pe "Why didn't you make it take you?"
    pe "Why didn't you save me?"

    ## She reaches for him.
    show nightmare_penny bleed_reach at dream_face, glitch("intense", "classic", "thick")
    with Dissolve(0.3)
    "She is close enough to touch now. She reaches for me with both hands, small and cold, and they close on my face."
    pe "Count me, brother. Count me twice."

    ## The scream, and the cut.
    window hide
    show nightmare_penny bleed_reach at dream_face_hold, glitch("crashed", "classic", "huge")
    show bg pro_forest_nightmare at cam_nightmare_held, glitch("crashed", "classic", "huge")
    with Dissolve(0.1)
    pause 0.5
    stop music
    stop heart
    stop breath
    scene black
    play sound pro_scream
    pause 1.6
    window show
    th "A scream. It's mine."
    window hide
    hide screen cinema
    with dissolve

################################################################################
## P.4 — Gullielmo Manor, ten years later. He wakes, and counts the beams.
################################################################################

label pro_4:
    $ speaking = None
    scene black
    ## Awake: breathing hard, heart pounding, the ceiling swimming into focus.
    $ renpy.music.set_volume(1.0, delay=0, channel="heart")
    $ renpy.music.set_volume(1.0, delay=0, channel="breath")
    play heart pro_heartbeat
    play breath pro_heavy_breathing
    show bg pro_ceiling at ceiling_wake
    with Dissolve(1.2)
    $ location_card("Gullielmo Manor, Tristan's bedroom", "Before dawn, ten years later")
    "I wake with my heart trying to climb out of my chest."
    "The ceiling. Dark beams. The smell of cold ash in the hearth. The north wind leaning on the shutters."
    "Home. Gullielmo Manor. I'm sixteen. I'm in my bed. I'm not on the road."
    play music pro_after_nightmare fadein 8.0
    th "Breathe."
    $ renpy.music.set_volume(0.6, delay=4.0, channel="breath")
    th "Count the beams. That's what the physician said. Find something real and count it."
    ## The eye goes from beam to beam.
    show bg pro_ceiling at ceiling_count_a
    $ renpy.music.set_volume(0.6, delay=4.0, channel="heart")
    th "One. Two. Three."
    "My hand finds my shoulder without asking me. The scar runs from the top of the shoulder halfway down my back, three raised ridges, puckered and pale."
    "Ten years, and it still aches in winter. It still aches after the dream."
    show bg pro_ceiling at ceiling_count_b
    stop breath fadeout 5.0
    $ renpy.music.set_volume(0.3, delay=4.0, channel="heart")
    th "Four. Five. Six."
    stop heart fadeout 4.0
    show bg pro_ceiling at ceiling_rest
    th "She's not here. She's never here. That's the whole point."
    play sound pro_window_knock
    ru "{i}(through the door){/i} Young master? You were shouting again."
    tr "I'm awake, Rudiger."
    show bg pro_bedroom at cam_bedroom
    with Dissolve(1.0)
    "The door opens a hand's width. Rudiger Samson leans in with a candle. Same age as me, a head taller, with the patient face of someone who has heard me shout in my sleep for most of his life."
    "Mother says he was the thinnest orphan she had ever seen when I dragged him in from the stable yard at seven. Nobody remembers who decided he was staying. I think it was me."
    ru "The forest again?"
    tr "Where else."
    ru "The physician left the poppy tonic in the cabinet."
    tr "The poppy tonic makes me sleep through the dream instead of waking up from it. That's worse."
    ru "As you say. Shall I stay?"
    menu:
        "\"Stay until I fall asleep.\"":
            $ c_prologue_2 = 1
            $ rud += 1
        "\"Go back to bed, Rudiger. I'll be fine.\"":
            $ c_prologue_2 = 2
    if c_prologue_2 == 1:
        ru "{i}(setting the candle down, sitting by the door){/i} Then I'll count the beams for you. One. Two..."
        tr "You don't have to do it out loud."
        ru "I find I do."
    if c_prologue_2 == 2:
        ru "You always say that, and you never are. Goodnight, young master."
        "The door closes. The candle goes with it."
    show bg pro_ceiling at ceiling_rest
    with Dissolve(1.5)
    "I lie in the dark and let the cold thought come, the one that always comes after. It's ugly. It's the only comfort I have."
    th "Even if she had lived, she wouldn't have lived long."
    th "Grey-white hair. Every physician in Aionia knows what it means. The Pale Curse. Children with that hair burn bright and go out early. Twelve years. Fourteen, if they're lucky."
    th "So maybe the monster only took what the sickness would have taken anyway."
    th "That's what I tell myself. Every time. And every time, I realise what kind of monster that thought makes me."
    th "And every time, the same question is waiting underneath it."
    $ clue("The forest night. The monster struck me, ignored me, and took only Penelope.")
    th "Why her and not me? It hit me. It had me. And if not me, why not both of us?"
    "Outside, the sky is starting to grey. In a season, I'm supposed to sit the entrance exam for Hollustia Academy."
    "I would rather sit in the forest again."
    scene bg black with dissolve
    stop music fadeout 3.0
    call title_card("PSYCOFANCY")
    jump prologue_done
