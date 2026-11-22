import random

FPS = 30
W, H = 270, 480
SCALE = 4  # upscale x4 -> 1080x1920

# Couleurs de la chaine Maths Monde
PINK = (247, 37, 133)
PURPLE = (114, 9, 183)
DBLUE = (58, 12, 163)
LBLUE = (67, 97, 238)
TURQ = (76, 201, 240)
WHITE = (255, 255, 255)
GOLD = (255, 208, 40)

INTRO = 110
N_OPS = 10

PHASES_NORMAL = [("spawn", 30), ("aim", 12), ("travel", 10), ("boom", 18),
                 ("result", 30), ("out", 6)]  # 106
# 2e tir rate : le laser passe a cote, son d'erreur, puis 2e essai reussi
PHASES_MISS = [("spawn", 30), ("aim", 12), ("travel", 10), ("miss", 12),
               ("aim2", 12), ("travel2", 10), ("boom", 18), ("result", 30),
               ("out", 6)]  # 140
MISS_OP = 1

OPS_X = [135, 82, 188, 105, 168, 62, 208, 118, 92, 178]
OP_CY = 150
OP_SPAWN = 30  # duree d'apparition d'une operation

FINALE_BRAVO_FRAMES = 6
FINALE_FIREWORK = [8, 30, 46, 66, 88, 108, 126, 148, 168, 190, 212, 232, 252]


def clampx(x):
    return max(24, min(W - 24, x))


OPS = []
op_start = INTRO
for i in range(N_OPS):
    phases = PHASES_MISS if i == MISS_OP else PHASES_NORMAL
    starts = {}
    acc = 0
    for (name, dur) in phases:
        starts[name] = (op_start + acc, dur)
        acc += dur
    tx = OPS_X[i % len(OPS_X)]
    OPS.append({"start": op_start, "total": acc, "starts": starts, "tx": tx,
                "miss_x": clampx(tx + 64)})
    op_start += acc

FINALE_START = op_start
TOTAL = FINALE_START + 280  # 1484 frames = 49.47 s

rng = random.Random(7)
FW_COLORS = [PINK, TURQ, LBLUE, PURPLE, GOLD, WHITE]
FIREWORKS = []
for k in range(len(FINALE_FIREWORK)):
    frame = FINALE_START + FINALE_FIREWORK[k] + rng.randint(0, 5)
    x = rng.randint(38, W - 38)
    y = rng.randint(70, 300)
    FIREWORKS.append((frame, x, y, FW_COLORS[k % len(FW_COLORS)]))


def op_x(i):
    return OPS[i]["tx"]


def miss_x(i):
    return OPS[i]["miss_x"]


def op_at(f):
    for i in range(N_OPS):
        if OPS[i]["start"] <= f < OPS[i]["start"] + OPS[i]["total"]:
            return i, f - OPS[i]["start"]
    return None, 0


def phase_of(i, f):
    k = f - OPS[i]["start"]
    for (name, dur) in (PHASES_MISS if i == MISS_OP else PHASES_NORMAL):
        if k < dur:
            return name, k, dur
        k -= dur
    return None, 0, 0


def booms_before(frame):
    n = 0
    for i in range(N_OPS):
        if frame >= OPS[i]["starts"]["boom"][0]:
            n += 1
    return n


def sfx_events():
    ev = []
    for i, op in enumerate(OPS):
        st = op["starts"]
        ev.append((op["start"] / FPS, 'spawn', i))
        for name in ("travel", "travel2"):
            if name in st:
                ev.append((st[name][0] / FPS, 'laser', i))
        if "miss" in st:
            ev.append((st["miss"][0] / FPS, 'miss', i))
        ev.append((st["boom"][0] / FPS, 'boom', i))
        ev.append((st["result"][0] / FPS, 'ding', i))
    ev.append((FINALE_START / FPS, 'fanfare', 0))
    for idx, (f, x, y, c) in enumerate(FIREWORKS):
        ev.append((f / FPS, 'pop', idx))
    return sorted(ev, key=lambda e: e[0])
