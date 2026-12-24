import asyncio
import math
import random

import pygame

W, H = 900, 800
random.seed(25)
TAU = math.tau

# Every point: (x, y, z, colour, size, appear_time, twinkle)
points = []


def add(x, y, z, colour, size, t, twinkle=False):
    points.append((x, y, z, colour, size, t, twinkle))


def shade(colour, amount):
    return tuple(max(0, min(255, int(c * amount))) for c in colour)


def build_floor():
    gold = (170, 155, 80)
    for radius in (70, 120, 215, 235):
        for i in range(int(radius * 1.3)):
            a = i / (radius * 1.3) * TAU
            add(
                radius * math.cos(a),
                0,
                radius * math.sin(a),
                shade(gold, random.uniform(.7, 1.1)),
                4,
                radius / 235 * 1.2
            )

    for spoke in range(12):
        a = spoke / 12 * TAU
        for r in range(130, 210, 7):
            add(
                r * math.cos(a),
                0,
                r * math.sin(a),
                gold,
                4,
                1.2
            )

    for _ in range(700):
        r, a = 235 * math.sqrt(random.random()), random.random() * TAU
        add(
            r * math.cos(a),
            0,
            r * math.sin(a),
            (80, 75, 45),
            3,
            r / 235 * 1.5
        )


def build_trunk():
    for y in range(0, 70, 5):
        for i in range(16):
            a = i / 16 * TAU
            add(
                14 * math.cos(a),
                y,
                14 * math.sin(a),
                shade((100, 65, 35), random.uniform(.7, 1.2)),
                6,
                1.5 + y / 100
            )


def build_leaves():
    tiers = 6

    for tier in range(tiers):
        base = 55 + tier * 45
        radius = 145 - tier * 21
        count = 1100 - tier * 140

        for _ in range(count):
            h = random.random() ** 1.4
            r = radius * (1 - h * .85) * random.uniform(.75, 1.05)
            a = random.random() * TAU
            y = base + h * 75

            green = random.choice([
                (45, 120, 50),
                (70, 150, 60),
                (35, 95, 45),
                (105, 170, 70)
            ])

            add(
                r * math.cos(a),
                y,
                r * math.sin(a),
                green,
                6,
                2 + y / 90
            )


def build_star():
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            if abs(dx) + abs(dy) <= 3:
                add(
                    dx * 4,
                    355 + dy * 4,
                    0,
                    (255, 225, 90),
                    5,
                    6.0,
                    True
                )


def build_lights():
    colours = [
        (255, 80, 90),
        (90, 170, 255),
        (255, 210, 70),
        (220, 110, 255),
        (90, 240, 190)
    ]

    for i in range(520):
        p = i / 520
        y = 70 + p * 240
        r = 135 * (1 - p) + 20
        a = p * TAU * 6

        add(
            r * math.cos(a) + random.uniform(-4, 4),
            y + random.uniform(-4, 4),
            r * math.sin(a) + random.uniform(-4, 4),
            random.choice(colours),
            5,
            6.5 + p * 2,
            True
        )


def build_box(cx, cz, s, colour, ribbon, t):
    step = 5
    steps = range(-s, s + 1, step)

    for u in steps:
        for v in steps:
            top = ribbon if abs(u) < step or abs(v) < step else colour

            add(
                cx + u,
                2 * s,
                cz + v,
                shade(top, 1.15),
                6,
                t
            )

            side = ribbon if abs(u) < step else colour
            y = v + s

            add(cx + u, y, cz + s, side, 6, t)
            add(cx + u, y, cz - s, shade(side, .8), 6, t)
            add(cx + s, y, cz + u, shade(side, .65), 6, t)
            add(cx - s, y, cz + u, shade(side, .9), 6, t)


def build_gifts():
    gold, white = (240, 200, 80), (235, 235, 235)

    gifts = [
        (145, 40, 20, (190, 45, 50), gold),
        (60, 150, 15, (60, 110, 190), white),
        (-90, 115, 20, (60, 145, 80), gold),
        (-150, -35, 15, (200, 150, 50), (190, 45, 50)),
        (-20, -155, 20, (150, 70, 170), white),
        (105, -110, 15, (190, 45, 50), white)
    ]

    for i, (x, z, s, c, r) in enumerate(gifts):
        build_box(x, z, s, c, r, 8.5 + i * .35)


def build_reindeer():
    fur, dark, cream = (176, 122, 76), (90, 60, 40), (235, 220, 190)

    centre = math.radians(-135)
    px, pz = 180 * math.cos(centre), 180 * math.sin(centre)
    fx, fz = -math.sin(centre), math.cos(centre)

    def part(f, y, side, colour, size=6):
        add(
            px + fx * f - fz * side,
            y,
            pz + fz * f + fx * side,
            shade(colour, random.uniform(.9, 1.1)),
            size,
            10.8 + y / 150
        )

    def blob(f, y, side, rf, ry, rs, colour):
        for i in range(-rf, rf + 1, 4):
            for j in range(-ry, ry + 1, 4):
                for k in range(-rs, rs + 1, 4):
                    if (
                        (i / rf) ** 2
                        + (j / ry) ** 2
                        + (k / rs) ** 2
                        <= 1.1
                    ):
                        part(f + i, y + j, side + k, colour)

    for leg_f in (-20, 20):
        for leg_side in (-8, 8):
            for y in range(0, 36, 4):
                part(
                    leg_f,
                    y,
                    leg_side,
                    dark if y < 8 else fur
                )

    blob(0, 46, 0, 32, 16, 12, fur)
    blob(-33, 54, 0, 8, 8, 4, cream)

    for i in range(8):
        blob(
            24 + i * 2,
            52 + i * 4,
            0,
            8,
            8,
            8,
            fur
        )

    blob(44, 86, 0, 16, 12, 12, fur)
    blob(58, 82, 0, 8, 8, 8, cream)

    part(68, 84, 0, (255, 40, 50), 10)

    for side in (-1, 1):
        part(50, 91, side * 13, (20, 15, 10), 6)
        blob(36, 96, side * 14, 4, 8, 4, fur)

        for i in range(10):
            part(
                40 - i,
                98 + i * 4,
                side * (6 + i * 2),
                cream
            )

        for i in range(1, 6):
            part(
                37 + i * 3,
                110 + i * 3,
                side * 12,
                cream
            )

            part(
                33 + i,
                122 + i * 4,
                side * 18,
                cream
            )


build_floor()
build_trunk()
build_leaves()
build_star()
build_lights()
build_gifts()
build_reindeer()

snow = [
    [
        random.uniform(0, W),
        random.uniform(0, H),
        random.uniform(15, 50)
    ]
    for _ in range(220)
]


def draw(screen, clock_time, angle):
    screen.fill((12, 14, 16))

    for flake in snow:
        x = (
            flake[0]
            + math.sin(clock_time + flake[2]) * 12
        ) % W

        y = (
            flake[1]
            + clock_time * flake[2]
        ) % H

        screen.fill((120, 125, 130), (x, y, 2, 2))

    cos_a, sin_a = math.cos(angle), math.sin(angle)
    tilt_c, tilt_s = math.cos(.33), math.sin(.33)

    visible = []

    for x, y, z, colour, size, appear, twinkle in points:
        age = clock_time - appear

        if age < 0:
            continue

        rx = x * cos_a - z * sin_a
        rz = x * sin_a + z * cos_a

        drop = max(0.0, 1 - age / .6) ** 2 * 40
        yy = y + drop - 150

        up = yy * tilt_c + rz * tilt_s
        depth = rz * tilt_c - yy * tilt_s

        scale = 800 / (800 + depth)
        light = 1 + rx / 600 - depth / 700

        if twinkle:
            light *= .85 + .45 * math.sin(
                clock_time * 4 + x + y
            )

        visible.append(
            (
                depth,
                W / 2 + rx * scale * 1.3,
                H / 2 - up * scale * 1.3 + 10,
                shade(colour, light),
                max(2, size * scale)
            )
        )

    visible.sort(
        key=lambda p: p[0],
        reverse=True
    )

    for _, sx, sy, colour, size in visible:
        screen.fill(
            colour,
            (
                sx - size / 2,
                sy - size / 2,
                size + 1,
                size + 1
            )
        )


async def main():
    pygame.init()

    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("Merry Christmas!")

    clock = pygame.time.Clock()

    font = pygame.font.SysFont("georgia", 40)
    text = font.render(
        "Merry Christmas!",
        True,
        (245, 225, 160)
    )

    elapsed = 0.0
    angle = 0.0
    dragging = False

    while True:
        dt = clock.tick(60) / 1000

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return

            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_ESCAPE
            ):
                return

            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_SPACE
            ):
                elapsed = 0.0

            if event.type == pygame.MOUSEBUTTONDOWN:
                dragging = True

            if event.type == pygame.MOUSEBUTTONUP:
                dragging = False

            if (
                event.type == pygame.MOUSEMOTION
                and dragging
            ):
                angle += event.rel[0] * .01

        elapsed += dt

        if not dragging:
            angle += dt * .4

        draw(screen, elapsed, angle)

        if elapsed > 12:
            text.set_alpha(
                min(
                    255,
                    int((elapsed - 12) * 180)
                )
            )

            screen.blit(
                text,
                text.get_rect(center=(W / 2, 60))
            )

        pygame.display.flip()

        # Required by Pygbag so the browser gets control
        # back between frames.
        await asyncio.sleep(0)


asyncio.run(main())