# Episode: "يحصل إيه لو الهوا اختفى ٦٠ ثانية؟" — the Friday Short (18 Dec), 9:16, 41.64 s of narration.
# The seven lines are the approved script, verbatim, one scene per line; the recording is main's, in audio/scene1..7.wav,
# and with the 0.15 s tail pad the build adds per scene the whole cut lands at 42.69 s, inside the 45 s cap.
#
# ONE PLACE, ONE CATASTROPHE. Every scene is the same dry shore and what changes is the air. The water Short moved to a
# new world every scene; this one holds still in one place on purpose: the viewer has to feel the same afternoon die
# around him, and the only thing that changes is what the sky is doing. The camera changes size and side so it is not
# seven copies of one framing.
#
# THE SKY DIES IN SCENE 3. Scenes 3 to 6 draw the world with WORLD_OPTS["sky"] = "void": with no atmosphere nothing
# scatters the light, so at midday the sky is black, the sun is a hard disc with no halo, there are no clouds and the
# stars are out. library/worlds/dry_shore.py reads that option (and "sky_at", the second the sky is fully dead, and
# "still", which stops the clouds drifting); with no option set the world draws exactly what it always drew.
#
# SCENE 1 IS THE OPENING RHYTHM Saber set this morning: he stands, takes the breath, the breath stops him, and the
# question bubble comes up on the pause in the recording. Measured on scene1.wav: the breath runs 0.20-0.84 s, the
# pause after it runs to 1.71 s, and the question starts there. The bubble opens at 1.28 s, so it is up and holding
# when he asks it. He is standing and breathing in that shot - not walking, not doing anything else.

import worlds as _W
import props                       # the library props: the tea glass WITH the approved grip

# ONE CAPTION SIZE FOR THE WHOLE FILM, picked so the longest line fits two lines (Main, 18 Dec). At the default 66 the
# countdown line broke into three with a single word on the last one, which reads as a mistake at any size.
# CAPTION_SIZE = 44  # MEASURED AGAINST THE PUBLISHED WATER SHORT: it uses the engine default, so this film uses it too
CAPTION_SIZE = None
CAPTION_BALANCE = True   # three even lines at his own size, no orphan word (Main, 18 Dec)

WORLD_OPTS = {}          # set per scene below: the air's own switches, read by the world while it draws

SHOT = {
    #        world      k     x    (wide reference; the tall frame carries x into its own width)
    # SEVEN SETUPS, ONE PER SCENE (Main, 18 Dec: S1, S2, S3 and S5 were the same straight-on framing, so four scenes read as
    # one shot with different captions). The world is the shore in all seven - that is Saber's call - so the camera and the
    # light do the work: his size and his side of the frame here, the sun's place and the horizon in each scene's air().
    1: ("shore",     0.34,  540),   # WIDE ESTABLISHING: eye level, him small in the lower third, the whole world around him
    2: ("shore",     0.62,  700),   # CLOSER, him to the right: the sun behind him, the light coming off his front
    3: ("shore",     0.40,  470),   # LOW: the black sky fills most of the frame and he stands against it
    4: ("shore",     0.54,  420),   # him left of centre, the bubble upper left, sand and stones in the foreground
    5: ("shore",     0.68,  540),   # TIGHT: chest and head, the sea a soft band behind. The closest the stage gives without a camera   # CLOSE-UP ON HIS FACE (Main, 18 Dec): head, open mouth, the sweat drop, the antenna with air above it, the sea a soft band behind. The 4th number is how far the whole figure is pushed DOWN the frame so a close head can be shot at all - his feet are far below the bottom edge
    6: ("shore",     0.36,  430),   # WIDE AND LOW with the wave coming: him small and braced against it
    7: ("shore",     0.56,  620),   # MEDIUM: the glass toward camera, the sun lower and warmer than the opening
}

_FEET = {n: _W.feet(n) for n in {v[0] for v in SHOT.values()}}


def stand(i):
    """(world, k, x, feet, y) for scene i: his size, where he stands, and the pelvis row that keeps his soles on the
    world's own ground line in the ratio being rendered. x is carried from the wide frame into the tall frame's width,
    so each scene keeps its own side of the frame instead of being reset to the middle."""
    world, k, x = SHOT[i]
    feet = _FEET[world][1] if VERT else _FEET[world][0]
    if VERT:
        x = int(round(x * VW / float(W)))
    return world, k, x, int(round(feet)), int(round(feet)) - 205 * k


def light(i):
    """One light per world state: a low warm sun on the living shore, and in the dead-air scenes the warm key is gone
    with the air - what is left is a hard cold sun and a dark frame. He still gets a shadow, because he is still on
    the sand: with no sky to fill it, it is harder and darker than the living shore's."""
    # THE NIGHT REACHES HIM TOO (owner, 18 Dec, from the review): the sky and the sea went black while he and the sand
    # stayed at noon, and the sand is the largest surface in frame. One night for the whole picture: the ground takes the
    # world's own cold ramp (deadair.ground, no longer switched off) and he takes the same ramp here - dark, cool, moonlit,
    # with the hard disc behind him as his only key.
    if i in (3, 4, 5, 6):
        subject_light(warm=(0.66, 0.70, 0.84), lo=0.46, hi=0.96, shadow_alpha=232, shadow_scale=1.25,
                      tilt=0.20, shadow_dir=-0.5, rim=0.26, rimcol=(196, 214, 255))
    else:
        subject_light(warm=(1.04, 0.96, 0.87), lo=0.64, hi=1.18, shadow_alpha=222, shadow_scale=1.18,
                      tilt=0.18, shadow_dir=-0.5, rim=0.36, rimcol=(255, 226, 186))


def air(sky=None, sky_at=0.0, still=False, horizon=0.0, cold=1, swell=1.0, soft_horizon=0, stars=1, sand_lift=1.0,
        sun_dx=0.0, sun_dy=0.0, moon_gain=1.0, moon_tint=None):
    """The air's switches for the scene that is about to draw. No option set is the world as it always was."""
    WORLD_OPTS.clear()
    if sky: WORLD_OPTS["sky"] = sky
    if sky_at: WORLD_OPTS["sky_at"] = float(sky_at)
    if still: WORLD_OPTS["still"] = 1
    if horizon: WORLD_OPTS["horizon"] = float(horizon)
    if not cold: WORLD_OPTS["cold"] = 0
    if moon_gain != 1.0: WORLD_OPTS["moon_gain"] = float(moon_gain)
    if moon_tint: WORLD_OPTS["moon_tint"] = tuple(moon_tint)
    if swell != 1.0: WORLD_OPTS["swell"] = float(swell)
    if soft_horizon: WORLD_OPTS["soft_horizon"] = 1
    if not stars: WORLD_OPTS["stars"] = 0
    if sand_lift != 1.0: WORLD_OPTS["sand_lift"] = float(sand_lift)
    if sun_dx: WORLD_OPTS["sun_dx"] = float(sun_dx)
    if sun_dy: WORLD_OPTS["sun_dy"] = float(sun_dy)


def body(t, amp=1.0, f=1.15, ph=0.0):
    """The stance is held: his legs are a constant and the idle's motion is his arms, his face and the world."""
    return still_stance()


def breathe(t, u, a=2.2, f=1.6):
    """A body standing still is still breathing: two pixels of rise and fall, so the figure is never a cut-out."""
    return a * math.sin(t * f)


def frame_xy(img, x, y):
    """A logical coordinate as a pixel on the frame that is about to be drawn: the tall frame is a narrow window on the
    logical canvas (CAM["ox"] is where the window starts), so anything measured off the frame goes through this."""
    if VERT:
        zf = img.size[0] / float(VW)
        return (x - CAM["ox"]) * zf, y * zf
    return x, y


def bubble_size(img, J, feet):
    """The bubble is sized to the character, not the frame: 0.65 of his on-screen height, antenna tip to feet. His height
    is measured on the frame that is about to be drawn (head joint to the ground row he stands on), never typed."""
    _, hy = frame_xy(img, J["head"][0], J["head"][1])
    _, fy = frame_xy(img, 0, feet)
    return int(round(1.05 * (fy - hy)))


def arabic_number(v):
    return "".join("٠١٢٣٤٥٦٧٨٩"[int(c)] for c in str(int(v)))


def plane_sil(d, cx, cy, L, ang, col=(24, 26, 32, 255)):
    """An airliner in profile as ONE connected silhouette: a tapered fuselage with a real nose, one swept wing out of
    the near side, a tail fin at the back, nose angled down. Bars read as a plus sign and overlapping polygons read as a
    blob (both seen on the 18 Dec stills), so this is a single closed outline: nothing to merge, nothing to lose."""
    ca, sa = math.cos(ang), math.sin(ang)

    def P(px, py):
        return (cx + (px * ca - py * sa) * L, cy + (px * sa + py * ca) * L)

    d.polygon([
        P(0.50, 0.10),    # nose, tipped down
        P(0.34, 0.02),    # upper nose
        P(0.10, -0.03),   # the spine, running back
        P(-0.10, -0.04),
        P(-0.16, -0.24),  # up the leading edge of the fin
        P(-0.26, -0.24),  # the fin's top
        P(-0.30, -0.02),  # trailing edge, down to the tail
        P(-0.34, 0.04),   # tail cone
        P(-0.18, 0.06),
        P(-0.02, 0.10),   # belly, under the wing root
        P(0.16, 0.13),
        P(0.34, 0.15),
    ], fill=col)
    # the swept wing, out of the near side and back from the root: part of the same body, drawn joined to it
    d.polygon([P(0.10, 0.06), P(-0.06, 0.34), P(-0.22, 0.34), P(-0.10, 0.04)], fill=col)


def bird(d, cx, cy, L, ang, col=(30, 32, 38)):
    """A bird tumbling: two wings that are not doing anything, because there is nothing for them to push against."""
    ca, sa = math.cos(ang), math.sin(ang)

    def P(px, py):
        return (cx + (px * ca - py * sa) * L, cy + (px * sa + py * ca) * L)

    w = max(2, int(L * 0.22))
    d.line([P(-0.5, -0.18), P(-0.12, 0.04), P(0.5, -0.22)], fill=col, width=w, joint="curve")


def s1(t, dur):
    u = t / dur
    world, k, x, feet, y = stand(1)
    air()                                   # the living sky: blue, the sun low on the right
    img = worldbg(world, t)
    light(1)
    # THE BREATH, on the recording's own clock: in from 0.20 s to 0.82 s, then the breath stops him and he holds it.
    inh = ease(min(1.0, max(0.0, (t - 0.20) / 0.62)))
    hold = ease(min(1.0, max(0.0, (t - 0.86) / 0.30)))
    rise = 7.0 * inh * (1.0 - 0.6 * hold)
    pose = dict(POSES["stand"], **body(t), ex="calm",
                la=-9 - 8 * inh * (1.0 - 0.5 * hold), ra=9 + 8 * inh * (1.0 - 0.5 * hold))
    J = place(img, pose, x, y - rise + breathe(t, u, 1.4, 1.1), k)
    # THE QUESTION BUBBLE, up on the pause and holding through the hook (the recording's pause is 0.84-1.71 s)
    img = thought_cloud(img, t, head=J["head"], size=bubble_size(img, J, feet), content="\u061f",
                        t_in=1.28, tin=0.52, hold=3.30, tout=0.30)
    return finish(img, t, dur)


def _clean_sky_top(img):
    """A THIN VERTICAL SQUIGGLE IN THE TOP OF THE SKY (measured, 18 Dec): scene 2 draws a grey wavy mark about ten pixels wide
    at x 0.44 of the frame, in the first 6% of rows, and it is static - it sits in the same columns at t=1.5 and t=3.6. It is
    a seam in the sky's own noise field, not a cloud and not part of him. The top of this world's sky is a smooth gradient
    with no clouds that high, so a median pass over those rows takes the mark out and leaves the gradient. Opt-in: this
    episode, this scene, and only the top band."""
    # THE SMEAR REPAIR IS A WORKAROUND, NOT A FIX (Main, 18 Dec): the mark is not in the world's plate, so a quiet day has to
    # find what adds it (docs/PARKED.md carries the columns and rows). Meanwhile the sky there is a smooth gradient and
    # nothing else, so the columns the mark occupies are rebuilt from the columns either side, row by row.
    a = np.asarray(img, np.float32).copy()
    x0, x1 = 468, 484                                    # measured: the mark sits in columns 471 to 480, plus a margin
    for y in range(a.shape[0]):
        row = a[y]
        if np.abs(row[x0 - 4] - row[x1 + 4]).max() > 40:  # a real edge crosses here (the sun's rim): leave it alone
            continue
        for x in range(x0, x1 + 1):
            k = (x - x0 + 1) / float(x1 - x0 + 2)
            row[x] = row[x0 - 1] * (1.0 - k) + row[x1 + 1] * k
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def s2(t, dur):
    u = t / dur
    world, k, x, feet, y = stand(2)
    air(still=True)                         # the air is gone: the clouds stop where they are
    img = worldbg(world, t)
    light(2)
    # he cups his ear and listens to nothing
    up = ease(min(1.0, max(0.0, (u - 0.08) / 0.34)))
    lean = ease(min(1.0, max(0.0, (u - 0.30) / 0.40)))
    pose = dict(POSES["stand"], **body(t), ex="calm",
                la=lerp(-9, -54, up), le=lerp(0, -34, up), ra=lerp(9, 12, lean))
    J = place(img, pose, x, y + breathe(t, u, 2.0, 1.3), k, rot=1.2 * lean)
    # sand runs out of his other hand and falls dead straight: with no air there is nothing to carry it sideways
    lay = layer(); d = ImageDraw.Draw(lay)
    hx, hy = J["handR"]
    rr = __import__("random").Random(2118)
    for j in range(90):
        ph = rr.uniform(0.0, 1.0)
        f = (t * 0.85 + ph) % 1.0
        gx = hx + rr.uniform(-6, 6) * (1.0 - 0.5 * f)
        gy = hy + f * (feet - hy + 30)
        r = rr.uniform(1.2, 2.6) * (1.0 + 0.5 * f)
        a = int(190 * (1.0 - 0.65 * f) * min(1.0, t / 0.8))
        d.ellipse([gx - r, gy - r, gx + r, gy + r], fill=(214, 190, 152, a))
    comp(img, lay)
    return finish(_clean_sky_top(img), t, dur)


def s3(t, dur):
    u = t / dur
    world, k, x, feet, y = stand(3)
    air(sky="void", sky_at=1.30, horizon=0.50, stars=0, sun_dy=-0.06, moon_gain=2.4, moon_tint=(33,36,40))   # LOW AND LOOKING UP: the black sky
                                            # fills most of the frame and the sun sits high in its upper right   # the sun is still up: a starry sky is a night sky   # the sky owns the top half; the sand stays day-lit under it
    img = worldbg(world, t)
    light(3)
    look = ease(min(1.0, max(0.0, (u - 0.22) / 0.34)))
    pose = dict(POSES["stand"], **body(t), ex="surprised",
                la=lerp(-9, -24, look), ra=lerp(9, 24, look))
    place(img, pose, x, y + breathe(t, u, 1.8, 1.2), k, rot=-5.5 * look)
    return finish(img, t, dur)


def bubble_falling(t, w=125, h=95):
    """What is inside the scene 4 bubble: an airliner coming down nose first and still rolled, and three birds tumbling
    beside it - nothing left to hold a wing up. Drawn at bubble size, so the plane can be a plane: at world size, up
    against the horizon, the same shape read as a black X (seen on the 09:36 still)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = min(1.0, max(0.0, t / 2.6))
    plane_sil(d, w * 0.50, h * (0.44 + 0.06 * f), w * 0.86, 0.30, col=(24, 26, 32, 255))
    return im


def s4(t, dur):
    u = t / dur
    world, k, x, feet, y = stand(4)
    air(sky="void", stars=0, sand_lift=1.14, horizon=0.30, moon_gain=2.4, moon_tint=(33,36,40))   # him left of centre, the bubble in the sky above   # the sky is already dead - the SAND is not: a dead sky over a day-lit beach
                                            # is the same contrast scene 3 lives on, and with the cold ground this
                                            # frame read as night on a black beach
    img = worldbg(world, t)
    light(4)
    look = ease(min(1.0, max(0.0, (u - 0.05) / 0.25)))
    pose = dict(POSES["stand"], **body(t), ex="scared",
                la=lerp(-9, -30, look), ra=lerp(9, 30, look))
    # NO ROTATION: leaning him back to look up lifted his soles 12 px off the world's ground row and the engine refused
    # the scene, which is the rule working. He looks up with his face and his arms instead.
    J = place(img, pose, x, y + breathe(t, u, 2.4, 1.5), k)
    # THE PLANE AND THE BIRDS GO IN THE BUBBLE (Saber's own rule, and Main's call today): the world cannot draw them big
    # enough or high enough to read, so what is happening becomes what he is picturing, and it moves inside the bubble.
    # He stands on the ground the whole time. The bubble opens on «الطيارة» and holds through the falling.
    # THE PLANE AND THE BIRDS IN THE BUBBLE (Main, 18 Dec). It cannot go in the sky: this world's visible sky band is
    # about a tenth of the tall frame, so a plane big enough to read does not fit in it, which is the same root cause as
    # scene 3. The bubble holds it, and the picture box inside the bubble was widened for pictures (engine/thought.py).
    # THE BUBBLE IS PART OF THE NIGHT TOO (owner, 18 Dec: one sky, one night). It is drawn after the world, so the world's
    # cold ramp never reached it and a daylight-white cloud hung in a black sky - the same fault as the sand, one layer up.
    # Drawn on its own layer first, graded by the same cool ramp, then laid on the frame.
    _bub = thought_cloud(Image.new("RGBA", img.size, (0, 0, 0, 0)), t, head=J["head"], size=bubble_size(img, J, feet),
                         content=bubble_falling(t), t_in=max(0.20, word_time(4, "الطيارة") - 0.30),
                         tin=0.50, hold=2.60, tout=0.30)
    import numpy as _np
    _a = _np.asarray(_bub.convert("RGBA")).astype(_np.float32)
    _a[..., 0] *= 0.46; _a[..., 1] *= 0.50; _a[..., 2] *= 0.64
    _bub = Image.fromarray(_np.clip(_a, 0, 255).astype(_np.uint8))
    img.paste(_bub, (0, 0), _bub)
    return finish(img, t, dur)


def s5(t, dur):
    u = t / dur
    world, k, x, feet, y = stand(5)
    # NO SKY IN THIS SHOT AT ALL (Main, 18 Dec): the horizon sat off the top of the frame, so what showed was a thin black
    # band with no stars and no disc in it, which reads as a letterbox rather than as a sky. The horizon is pushed above
    # the frame instead: ground from edge to edge, which is honest for the closest shot in the film.
    air(sky="void", still=True, stars=0, horizon=0.42, moon_gain=2.4, moon_tint=(33,36,40))   # TIGHT: the sea a soft band behind his chest      # the air is gone here too: black sky, the water flat, the sand still lit
    img = worldbg(world, t)
    light(5)
    # the last of the air in his blood: he is holding what is left, and it is going
    sink = ease(min(1.0, max(0.0, (u - 0.10) / 0.80)))
    # HIS HAND IS FLAT ON HIS CHEST (Main, 18 Dec): the line is oxygen in his blood, so he is feeling for it. The right
    # arm comes across the body, the elbow folds, and the palm lands on the chest plate; the left stays down.
    # BOTH ARMS WHOLE AND BOTH HANDS IN FRAME (Main, 18 Dec): the chest-crossing pose folded one arm behind the torso and the
    # frame showed a shoulder disc with nothing after it. He stands with both arms at his sides, slightly out, and the fear
    # is carried by the face and the small sink of the body instead of by a hand.
    pose = dict(POSES["stand"], **body(t), ex="scared",
                la=lerp(-9, -17, sink), le=lerp(0, -6, sink),
                ra=lerp(9, 17, sink), re=lerp(0, 6, sink))
    place(img, pose, x, y + breathe(t, u, 3.0, 1.6) + 5 * sink, k, rot=2.5 * sink)
    # THE COUNTDOWN IS THE LINE: twenty seconds, then the lights go out. A number on screen carries its title.
    # THE NUMBER SITS BESIDE HIM, NOT ON HIM: at the top centre it landed on his antenna and read as a stray mark
    # (seen on the 09:52 sheet). He stands in the middle of this shot, so the countdown takes the right of the frame.
    # THE NUMBER IS ١٥ (Main, 18 Dec, re-recorded line): the script was corrected from twenty seconds to fifteen, and
    # the number on screen follows the voice, never the other way round. It holds for the whole line.
    # countdown was wrong twice over - it showed ١٢ while he said twenty, and twenty numbers in the last two seconds of
    # the scene cannot be read anyway. It pulses instead, so it is alive without lying.
    FW = VW if VERT else W
    FH = VH if VERT else H
    cx = int(1080 * 0.46)   # and x is in the 1080-wide canvas; 0.66 sat too near the right edge once the word went
    num_y = int(1920 * 0.308)    # measured: 0.19 landed on his antenna, 0.245 sat against the top edge
    # THE NUMBER AND ITS WORD IN ONE STRING: a separate label call landed nowhere visible, three times over, while this
    # call draws. The line is on screen in the caption anyway; what the number needs is its unit beside it.
    # THE PLATE IS GONE FROM THIS SCENE (Main, 18 Dec). It was never the scene's to place: in the tall cut the engine's own
    # placement rule decides where a live number sits, from his body mask, and the row the scene asks for is only a hint -
    # measured over three renders, five per cent of canvas moved it eight per cent of frame, and it could not be put in the
    # top band from here. A half-placed plate is worse than no plate, and the caption already says «يكفي ١٥ ثانية» in three
    # clean lines. The rule fix is on the parked list in docs/PARKED.md.
    # THE LABEL UNDER THE NUMBER, in two short lines: one long line at a size that fits the tall window came out so small
    # it read as a smudge, and title() centres on the wide frame's mid-line, which in the tall frame is outside the
    # window. Two lines, drawn in the window's own coordinates, read at phone size.

    return finish(img, t, dur)


def s6(t, dur):
    u = t / dur
    world, k, x, feet, y = stand(6)
    feet = feet + 9            # the lean puts his soles high; this sets them back on the world ground row; this sets them back on the world's ground row
    y = feet - 205 * k
    # THE WAVE DOES IT, NOT THE DUST (Main, 18 Dec, final mechanism). The line is «هيرجع كموجة بتضرب كل حاجة» - a wave hitting
    # everything - and we are on a shore, so the world's own sea is the thing that says it: the swell comes back at full size
    # and violent where it was dead flat in scenes 3 and 5. The dust mass is gone; what is left of it is a little sand lifting
    # off the beach at his feet.
    air(sky="void", swell=3.4, horizon=0.40, stars=0, moon_gain=2.4, moon_tint=(33,36,40))   # the air is arriving, not leaving: the sand is lit and the sky is the only dead thing
    img = worldbg(world, t)
    light(6)
    # THE AIR COMES BACK AS A HIT, NOT AS A WAVE (Main, 18 Dec, last change of the round). Three passes went into a
    # silhouette that had to convince on its own and it never did: a billow has no face and a crest reads as a dune range.
    # So the wave is not drawn at all. What is drawn is the hit: a low dust front rolling in at his feet, streaks crossing
    # the frame at speed, and him bracing into it. The motion carries the wave; nothing has to read as a mountain.
    FW = VW if VERT else W
    FH = VH if VERT else H
    rr = __import__("random").Random(606)
    cols = np.arange(FW, dtype=np.float32)
    _nx = cols[None, :] / FW
    _ny = np.arange(FH, dtype=np.float32)[:, None] / FH
    # 1. THE WALL OF AIR BEHIND HIM, WITH ITS EDGE AT HIS ANKLES (Main, 18 Dec, last pass on this scene). The first version
    #    filled the frame from the bottom up, so it bleached the stones and the sand in front of him and read as fog. The
    #    front is now the region BEHIND him: its edge is a ragged line that arrives at his ankles - higher on the side it is
    #    coming from - and everything above that line, up to the sea, is the mass. The sand in front of him stays clean.
    climb = ease(min(1.0, t / (dur * 0.75)))
    ragged = (np.sin(cols * 0.0055 + 0.4) * 0.030 + np.sin(cols * 0.017 - 1.1) * 0.013
              + np.sin(cols * 0.043 + 2.2) * 0.005)      # long swells with a little grit on them, not a sawtooth
    edge_y = FH * (0.86 - 0.20 * climb) + ragged * FH - FH * 0.06 * (1.0 - _nx[0])   # higher on the left, where it comes from
    edge_y = edge_y[None, :]
    # THE FRONT HAS A HEAD (Main, 18 Dec): filling everything above the ankle line buried the sky, so the mass read as a
    # curtain in front of the world instead of something arriving through it. It now stops under a rounded, tumbling head,
    # with sky above it - the dome is a slow wave along the width, so the top rolls rather than cutting a level.
    # ONE CONTINUOUS SHEET, NOT A BODY WITH A HEAD (Main, 18 Dec, final pass on this scene). The humped top read as a hill on
    # the right and it was the first thing the eye went to. The front is a sheet of sand lifting off the ground now: its top
    # edge crosses the whole frame at ankle to knee height, higher on the left where it arrives, shallow and even, and the
    # lit line runs its full width. No second peak, no tent.
    head_h = FH * (0.045 + 0.025 * climb)   # only the sand lifting at his feet now: the sea carries the wave
    lift = 0.92 + 0.06 * np.sin(cols * 0.0085 + 1.4) + 0.02 * np.sin(cols * 0.023 - 0.6)   # shallow unevenness, never a peak
    head_y = edge_y - head_h * lift[None, :]
    under_head = np.clip((_ny * FH - head_y) / (FH * 0.045), 0.0, 1.0) ** 0.8           # 0 above the sheet, 1 below its top edge
    depth = np.clip((edge_y - _ny * FH) / (FH * 0.10), 0.0, 1.0) ** 0.6 * under_head    # clean sand below the edge
    _g = np.random.RandomState(61).rand(48, 48).astype(np.float32)
    grain = 0.55 + 0.45 * np.asarray(Image.fromarray((_g * 255).astype(np.uint8)).resize((FW, FH), Image.BICUBIC),
                                     np.float32) / 255.0
    # THE MASS HAS POCKETS: one flat alpha over the whole band is a sheet of frosted glass. Coarse patches let the sea and
    # the sky show through where the air is thin, so it reads as dust with density in it.
    _p = np.random.RandomState(63).rand(9, 6).astype(np.float32)
    pockets = 0.35 + 0.65 * np.asarray(Image.fromarray((_p * 255).astype(np.uint8)).resize((FW, FH), Image.BICUBIC),
                                       np.float32) / 255.0
    roll = 0.72 + 0.28 * np.clip((_nx[0] - 0.05), 0.0, 1.0)[None, :]                  # brighter toward the sun side
    dust = Image.new("RGBA", (FW, FH), (226, 200, 158, 0))   # warm sand-ochre grit, not grey fog
    dust.putalpha(Image.fromarray((depth * grain * pockets * roll * 130).clip(0, 255).astype(np.uint8)))
    comp(img, dust)
    # THE CREST: the lit top of the wall, the line the eye follows. Bright, thin, ragged, and only as wide as the wave.
    crest = np.clip(1.0 - np.abs(_ny * FH - head_y) / (FH * 0.016), 0.0, 1.0) ** 0.8   # the lit top edge, full width
    cl = Image.new("RGBA", (FW, FH), (252, 232, 190, 0))
    cl.putalpha(Image.fromarray((crest * 165).clip(0, 255).astype(np.uint8)))
    comp(img, cl)
    # 2. THE STREAKS: the air itself moving past the lens. Warm, long, and faster than anything else in the scene.
    st = Image.new("RGBA", (FW, FH), (255, 226, 178, 0))
    sd = ImageDraw.Draw(st)
    rs = __import__("random").Random(907)
    # THE STREAKS BELONG TO THE FRONT, NOT TO THE WHOLE PICTURE (Main, 18 Dec): they ran from the top of the sky to the
    # bottom of the frame and read as scratches on the film. They now live in the band the front occupies - from just above
    # his feet down - and they are shorter and fewer, so they are the air arriving at him and not a texture over the frame.
    for _ in range(30):
        sy = rs.uniform(0.30, 0.95) * FH
        if sy > edge_y[0, min(FW - 1, int(rs.uniform(0, FW)))]: continue     # nothing in the clean sand in front of him
        sp = rs.uniform(1.5, 4.2)
        off = (t * sp * FW * 0.55 + rs.uniform(0, FW)) % (FW * 1.6) - FW * 0.3
        ln = rs.uniform(0.10, 0.30) * FW
        lean = ln * rs.uniform(0.10, 0.26)                                   # all of them leaning the way the air is moving
        sd.line([(off, sy), (off + ln, sy - lean)],
                fill=(255, 232, 190, int(rs.uniform(90, 170))), width=max(1, int(FW * rs.uniform(0.0012, 0.0028))))
    comp(img, st.filter(ImageFilter.GaussianBlur(max(1, int(FW * 0.0018)))))
    # HE BRACES INTO IT: one arm up over his head, the other down and braced, both feet planted, leaning into the front.
    # This is the shot now - the hit is what he does about it, not a shape in the sky.
    hit = ease(min(1.0, max(0.0, (u - 0.12) / 0.30)))
    pose = dict(POSES["stand"], **body(t), ex="scared",
                la=lerp(-9, -132, hit), ra=lerp(9, 30, hit), le=lerp(0, -34, hit), re=lerp(0, -12, hit))
    place(img, pose, x, y + breathe(t, u, 2.6, 1.9), k, rot=-2.0 * hit)
    return finish(img, t, dur)


def _no_black_row(img):
    """ONE ROW OF THE CLOSING FRAME CAME OUT PURE BLACK (measured, 18 Dec): row 469 of 1920, every column (0,0,0), one pixel
    tall, across the middle of a bright sky. It is not the horizon join - it is present in scene 7 before and after the
    horizon blend and absent in scenes 1, 2, 3 and 6 - and finding which plate draws it is a quiet-day job (docs/PARKED.md).
    This copies the row above it across instead, so the closing frame ships without a line through the sky. Opt-in: this
    episode only, and it does nothing at all unless a row is exactly zero."""
    a = np.asarray(img, np.float32).copy()
    bad = np.where(a.max(axis=(1, 2)) < 1.0)[0]
    for y in bad:
        a[y] = a[y - 1] if y > 0 else a[y + 1]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def s7(t, dur):
    u = t / dur
    world, k, x, feet, y = stand(7)
    air(soft_horizon=1, sun_dy=0.055)     # the close: the sun lower and warmer than the opening                     # the air is back: the sky is blue again and the steam can rise. The
                                            # horizon is drawn as air, not as an edge: the hard join was a dead
                                            # straight line across the sky and it was the one fault left in this frame.
    img = _no_black_row(worldbg(world, t))   # and the one row that came out black is repaired here (see the helper)
    light(7)
    # THE CLOSING (Saber's rule): the original glass, held, with its steam. The steam is the proof the air is back.
    # THE APPROVED GRIP (Saber, 18 Dec: «احنا كان عندنا ماسكه ... حاطينها في الانجن. ليه دي اتغيرت؟»). The engine has TWO
    # glasses: the old bare `glass()`, which draws the vessel and nothing else, and `props.tea_glass`, added on 12 Dec
    # (commit 1a64e7a) as "episode 1's own tea glass ... with his fist closed round the bottom of it and the thumb across
    # the front, and steam as soft fading wisps". This scene was written against the OLD one, so the rig drew its own
    # mitten beside a floating glass. Nothing was reverted and nothing was overridden - the closing scene simply called
    # the wrong function. It calls the approved one now, and declares the hand before he is placed so the mitten is not
    # drawn under it (that is what `held_hand` is for).
    lift = ease(min(1.0, max(0.0, (u - 0.25) / 0.40)))
    pose = dict(POSES["stand"], **body(t), ex="happy", ra=lerp(9, 4, lift), re=lerp(0, 2, lift), la=lerp(-9, -118, lift))
    props.held_hand("R")
    J = place(img, pose, x, y + breathe(t, u, 2.2, 1.2), k)
    hx, hy = J["handR"]
    if CAM["vert"]:                      # the joint comes back in the tall cut's logical rows; the prop draws in frame px
        hx, hy = (hx - CAM["ox"]) * ZVX[0], hy * ZVX[0]
    gs = 1.24 if CAM["vert"] else 0.62
    props.tea_glass(img, hx, hy - 1, s=gs, slosh=math.sin(t * 2.0) * 0.25,
                    hand_col=props.HAND_YEL, steam_t=t, k=k)
    return finish(img, t, dur)


SCN = [s1, s2, s3, s4, s5, s6, s7]

SCENES = [
 'يحصل إيه لو الهوا اختفى ٦٠ ثانية؟',
 'أول حاجة هتحسها إن الدنيا بقت ساكتة خالص، مفيش صوت لأي حاجة.',
 'والسما هتبقى سودا في عز النهار، لأن الهوا هو اللي بيفرش اللون الأزرق.',
 'والطيارة والطير هيقعوا، لأن الجناح محتاج هوا يتسند عليه.',
 'وانت عندك أكسجين في دمك يكفيك ١٥ ثانية تقريباً، وبعدها الوعي بيروح.',
 'ولما الهوا يرجع، مش هيرجع بهدوء، هيرجع كموجة بتضرب كل حاجة.',
 'ده كان دِيمِي، ويحصل إيه لو؟']
