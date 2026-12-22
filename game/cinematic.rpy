## Cinematic toolkit for the Prologue: art, audio, camera moves, letterbox,
## film grain, speaker focus, blood VFX and the shakes. Hand-written.
## The glitch effect itself lives in glitch_shader.rpy (by GRIMUMU).

################################################################################
## Audio
################################################################################

init python:
    ## Loops that sit under the music: hooves and the (very quiet) insects.
    renpy.music.register_channel("hooves", mixer="sfx", loop=True)
    renpy.music.register_channel("insects", mixer="sfx", loop=True)
    ## A second one-shot channel so a roar and a hit can overlap.
    renpy.music.register_channel("sfx2", mixer="sfx", loop=False)
    ## Tristan's body: looping heartbeat and breathing.
    renpy.music.register_channel("heart", mixer="sfx", loop=True)
    renpy.music.register_channel("breath", mixer="sfx", loop=True)

define audio.pro_forest_bgm = "audio/bgm/forest_road.ogg"
define audio.pro_lullaby_slowed = "audio/bgm/lullaby_slowed.ogg"
define audio.pro_hooves = "audio/sfx/horse_walking.ogg"
define audio.pro_insects = "audio/sfx/insects.ogg"
define audio.pro_window_knock = "audio/sfx/window_knock.ogg"
define audio.pro_horse_screech = "audio/sfx/horse_screech.ogg"
define audio.pro_monster_roar = "audio/sfx/monster_roar.ogg"
define audio.pro_carriage_hit = "audio/sfx/carriage_hit.ogg"
define audio.pro_heartbeat = "audio/sfx/heartbeat.ogg"
define audio.pro_heavy_breathing = "audio/sfx/heavy_breathing.ogg"
define audio.pro_scream = "audio/sfx/tristan_scream.ogg"
define audio.pro_after_nightmare = "audio/bgm/after_nightmare.ogg"
## Title screen. menu_music.ogg is kept out of the public repo (its licence
## forbids redistribution in open-source projects); without it the title
## screen falls back to the forest road theme.
define audio.menu_music = "audio/bgm/menu_music.ogg"

################################################################################
## Art
################################################################################

## Backgrounds are 1360x800, a little bigger than the screen, so the camera
## has room to drift.
## Playtest of the new Prologue backgrounds. The originals are still in
## images/prologue/; the title screen keeps using forest_nightmare.png.
image bg pro_forest_road = "images/prologue/new_bg/newbg_forest_road.png"
image bg pro_forest_night = "images/prologue/new_bg/newbg_forest_road_night.png"
image bg pro_forest_carriage = "images/prologue/new_bg/newbg_forest_road_carriage.png"
image bg pro_forest_carriage_night = "images/prologue/new_bg/newbg_forest_road_carriage_night.png"
image bg pro_carriage_inside = "images/prologue/new_bg/newbg_carriage_interior_dusk.png"
image bg pro_carriage_inside_night = "images/prologue/new_bg/newbg_carriage_interior_night.png"
image bg pro_forest_nightmare = "images/prologue/new_bg/newbg_forest_nightmare.png"
image bg pro_ceiling = "images/prologue/new_bg/newbg_ceiling.png"
image bg pro_bedroom = "images/prologue/new_bg/newbg_manor_bedroom_night.png"

image penny neutral = "images/prologue/penny_bust_neutral.png"
image penny pouting = "images/prologue/penny_bust_pouting.png"
image penny smiling = "images/prologue/penny_bust_smiling.png"
image penny smug = "images/prologue/penny_bust_smug.png"
image penny taken_shaded = "images/prologue/penny_taken_shaded.png"
image penny taken_flat = "images/prologue/penny_taken_flat.png"

image nightmare_penny full = "images/prologue/penny_full.png"
image nightmare_penny bleed_smile = "images/prologue/penny_bleed_smile.png"
image nightmare_penny bleed_angry = "images/prologue/penny_bleed_angry.png"
image nightmare_penny bleed_reach = "images/prologue/penny_bleed_reach.png"

image tristan silhouette = "images/prologue/tristan.png"
image mother motherly = "images/prologue/mother_motherly.png"
image mother genuine = "images/prologue/mother_genuine.png"
## Mirrored: Mother turned to face Penny across the carriage.
image mother motherly_turned = Transform("images/prologue/mother_motherly.png", xzoom=-1)
image mother genuine_turned = Transform("images/prologue/mother_genuine.png", xzoom=-1)

image monster = "images/prologue/monster.png"
image moon_glow = "images/prologue/fx/moon_glow.png"
image vignette_cine = "images/prologue/fx/vignette.png"

image blood_splat = "images/prologue/blood_splat.png"
image blood_spray = "images/prologue/blood_spray.png"
image blood_slash = "images/prologue/blood_slash.png"
image claw_scratch = "images/prologue/claw_scratch.png"

image film_grain:
    "images/prologue/fx/grain1.png"
    zoom 2.0
    0.07
    "images/prologue/fx/grain2.png"
    zoom 2.0
    0.07
    "images/prologue/fx/grain3.png"
    zoom 2.0
    0.07
    repeat

################################################################################
## Letterbox, grain and vignette over the whole prologue
################################################################################

define CINE_BAR = 64

screen cinema():
    ## Under the textbox (say screen is zorder 0), over the scene.
    zorder -10
    add "vignette_cine"
    add "film_grain" alpha 0.045
    add Solid("#000") xysize (1280, CINE_BAR) ypos 0 at bar_top
    add Solid("#000") xysize (1280, CINE_BAR) yalign 1.0 at bar_bottom

transform bar_top:
    on show:
        yoffset -CINE_BAR
        easein 1.2 yoffset 0
    on hide:
        easeout 1.0 yoffset -CINE_BAR

transform bar_bottom:
    on show:
        yoffset CINE_BAR
        easein 1.2 yoffset 0
    on hide:
        easeout 1.0 yoffset CINE_BAR

################################################################################
## Speaker focus: whoever is talking stays lit, the others fall back.
################################################################################

default speaking = None

init -1 python:
    class SpeakerFocus(object):
        def __init__(self, tag):
            self.tag = tag
        def __call__(self, event, interact=True, **kwargs):
            if event == "begin":
                store.speaking = self.tag

    def _narration_focus(event, interact=True, **kwargs):
        if event == "begin":
            store.speaking = None

    config.all_character_callbacks.append(_narration_focus)

    class FocusFn(object):
        def __init__(self, tag):
            self.tag = tag
            self.level = 1.0
        def __call__(self, trans, st, at):
            target = 1.0 if store.speaking in (None, self.tag) else 0.0
            self.level += (target - self.level) * 0.25
            if abs(target - self.level) < 0.01:
                self.level = target
            k = 1.0 - self.level
            trans.matrixcolor = BrightnessMatrix(-0.22 * k) * SaturationMatrix(1.0 - 0.45 * k)
            return 0.04

    def focus(tag):
        return Transform(function=FocusFn(tag))

################################################################################
## Camera moves and grades
################################################################################

## Night grade: cool, a touch desaturated.
define GRADE_NIGHT = TintMatrix("#c4cdf0") * SaturationMatrix(0.85) * BrightnessMatrix(0.0)
define GRADE_DREAD = TintMatrix("#b6bfdf") * SaturationMatrix(0.55) * BrightnessMatrix(-0.12)
define GRADE_NIGHTMARE = TintMatrix("#e0b8bc") * SaturationMatrix(0.4) * BrightnessMatrix(0.03)

## Opening shot: start close, pull out slowly along the road.
transform cam_establish:
    subpixel True
    matrixcolor GRADE_NIGHT
    xalign 0.5 yalign 0.6 zoom 1.18
    easein 16.0 zoom 1.0 yalign 0.5

## Slow sideways drift for a held shot.
transform cam_drift:
    subpixel True
    matrixcolor GRADE_NIGHT
    xalign 0.0 yalign 0.5 zoom 1.0
    linear 40.0 xalign 1.0
    linear 40.0 xalign 0.0
    repeat

## Inside the carriage: centred, with a slow creep forward.
transform cam_inside:
    subpixel True
    matrixcolor GRADE_NIGHT
    xalign 0.5 yalign 0.5 zoom 1.0 blur 0
    ease 30.0 zoom 1.06

## The bedroom door, seen from the bed.
transform cam_bedroom:
    subpixel True
    matrixcolor BrightnessMatrix(0.0)
    xalign 0.5 yalign 0.5 yoffset 0 zoom 1.0 blur 0
    ease 24.0 zoom 1.06

## The quiet: colour drains, the camera creeps in.
transform cam_dread:
    subpixel True
    matrixcolor GRADE_NIGHT
    xalign 0.5 yalign 0.5 zoom 1.0
    ease 6.0 matrixcolor GRADE_DREAD zoom 1.08

## Monster shots: background thrown out of focus.
transform cam_blur_far:
    subpixel True
    matrixcolor GRADE_DREAD
    xalign 0.5 yalign 0.5 zoom 1.0 blur 0
    ease 1.5 blur 7

transform cam_blur_close:
    subpixel True
    matrixcolor GRADE_DREAD * BrightnessMatrix(-0.15)
    xalign 0.5 yalign 0.5 zoom 1.06 blur 7
    ease 1.0 blur 14

## Tristan's sight failing while Penny is carried off.
transform vision_blur(b0=0, b1=2, d0=0.0, d1=0.0):
    subpixel True
    blur b0 matrixcolor BrightnessMatrix(-d0) * SaturationMatrix(1.0 - d0)
    ease 1.6 blur b1 matrixcolor BrightnessMatrix(-d1) * SaturationMatrix(1.0 - d1)

## Nightmare forest.
transform cam_nightmare:
    subpixel True
    matrixcolor GRADE_NIGHTMARE
    xalign 0.5 yalign 0.5 zoom 1.0 blur 0
    ease 30.0 zoom 1.08

transform cam_nightmare_blur:
    subpixel True
    xalign 0.5 yalign 0.5 zoom 1.05 blur 0
    matrixcolor GRADE_NIGHTMARE * BrightnessMatrix(0.0)
    ease 1.2 blur 12 zoom 1.1 matrixcolor GRADE_NIGHTMARE * BrightnessMatrix(-0.04)

transform cam_nightmare_held:
    xalign 0.5 yalign 0.5 zoom 1.1 blur 12
    matrixcolor GRADE_NIGHTMARE * BrightnessMatrix(-0.04)

## Waking: the ceiling swims into focus, still shaking a little.
transform ceiling_wake:
    subpixel True
    xalign 0.5 yalign 0.5 zoom 1.2 blur 14 matrixcolor BrightnessMatrix(-0.2)
    ease 3.5 blur 0 zoom 1.08 matrixcolor BrightnessMatrix(0.0)
    block:
        ease 1.1 yoffset -4
        ease 1.1 yoffset 3
        repeat

## Counting: the eye travels along the beams.
transform ceiling_count_a:
    subpixel True
    yoffset 0 blur 0 matrixcolor BrightnessMatrix(0.0)
    xalign 0.5 yalign 0.5 zoom 1.08
    ease 1.0 zoom 1.35 xalign 0.0
    ease 6.0 xalign 0.5

transform ceiling_count_b:
    subpixel True
    yoffset 0 blur 0 matrixcolor BrightnessMatrix(0.0)
    xalign 0.5 yalign 0.5 zoom 1.35
    ease 6.0 xalign 1.0

## Still.
transform ceiling_rest:
    subpixel True
    yoffset 0 blur 0 matrixcolor BrightnessMatrix(0.0)
    xalign 1.0 yalign 0.5 zoom 1.35
    ease 6.0 zoom 1.05 xalign 0.5

################################################################################
## Sprite placement
################################################################################

transform cine_pos(x=0.5, z=0.62):
    subpixel True
    xanchor 0.5 yanchor 1.0 xpos x ypos 1.03 zoom z
    on show:
        alpha 0.0 yoffset 18
        easein 0.9 alpha 1.0 yoffset 0
    on hide:
        easeout 0.6 alpha 0.0

## A slow breath, so held shots never look frozen.
transform breathe:
    subpixel True
    block:
        ease 2.6 yoffset -3
        ease 2.6 yoffset 0
        repeat

## Monster, from afar: small, at the end of the road.
transform monster_far:
    subpixel True
    xanchor 0.5 yanchor 1.0 xpos 0.5 ypos 0.76 zoom 0.27 alpha 0.0
    easein 2.0 alpha 1.0 zoom 0.31

## Monster, close: fills the frame, still creeping in.
transform monster_close:
    subpixel True
    xanchor 0.5 yanchor 0.0 xpos 0.5 ypos -0.12 zoom 1.05 alpha 0.0
    easein 0.25 alpha 1.0
    linear 12.0 zoom 1.18

transform glow_far:
    xalign 0.5 yalign 0.6 zoom 0.7 alpha 0.0
    ease 2.0 alpha 1.0

transform glow_close:
    xalign 0.5 yalign 0.3 zoom 1.4 alpha 0.9

## Penny being carried off.
transform taken_pos:
    subpixel True
    xanchor 0.5 yanchor 1.0 xpos 0.52 ypos 1.0 zoom 0.58
    linear 14.0 xpos 0.6 ypos 0.96 zoom 0.54

## Nightmare Penny: walks in, then closes the distance.
transform dream_far:
    subpixel True
    xanchor 0.5 yanchor 1.0 xpos 0.5 ypos 1.02 zoom 0.42 alpha 0.0
    ease 3.0 alpha 1.0 zoom 0.46

transform dream_mid:
    subpixel True
    xanchor 0.5 yanchor 1.0 xpos 0.5 ypos 1.06 zoom 0.5
    ease 0.8 zoom 0.58

transform dream_hold:
    subpixel True
    xanchor 0.5 yanchor 1.0 xpos 0.5 ypos 1.06 zoom 0.58

transform dream_near:
    subpixel True
    xanchor 0.5 yanchor 0.0 xpos 0.5 ypos 0.175 zoom 0.58
    ease 1.6 zoom 0.8 ypos 0.1

transform dream_face:
    subpixel True
    xanchor 0.5 yanchor 0.0 xpos 0.5 ypos 0.1 zoom 0.85
    ease 2.0 zoom 1.0 ypos 0.09

transform dream_face_hold:
    subpixel True
    xanchor 0.5 yanchor 0.0 xpos 0.5 ypos 0.09 zoom 1.0

################################################################################
## VFX
################################################################################

## Blood that bursts on, hangs, and fades.
transform blood_burst(hold=1.4, a=0.95):
    subpixel True
    xalign 0.5 yalign 0.5 zoom 1.12 alpha 0.0
    linear 0.06 alpha a zoom 1.0
    pause hold
    linear 1.4 alpha 0.0

## Blood that stays on screen.
transform blood_stay(a=0.85):
    subpixel True
    xalign 0.5 yalign 0.5 zoom 1.1 alpha 0.0
    linear 0.08 alpha a zoom 1.0

define whiteflash = Fade(0.04, 0.0, 0.35, color="#ffffff")
define slowdissolve = Dissolve(2.5)
define longdissolve = Dissolve(4.0)

## Shakes, for the impacts.
define heavy_shake = Move((0, 18), (0, -18), .06, bounce=True, repeat=True, delay=.7)
define side_shake = Move((22, 0), (-22, 0), .05, bounce=True, repeat=True, delay=.5)
