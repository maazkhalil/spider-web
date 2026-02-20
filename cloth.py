import pygame, math
pygame.init()
s = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
W, H, clock = s.get_width(), s.get_height(), pygame.time.Clock()

cx, cy = W//2, H//2
rings = 25
spokes = 32
radius = min(W, H) * 0.45  # web fills most of the screen
spacing = radius / rings

# Build particles: center + ring points
# Each particle: [x, y, old_x, old_y, pinned]
P = [[cx, cy, cx, cy, 1]]  # center point, pinned

for r in range(1, rings+1):
    for sp in range(spokes):
        angle = 2 * math.pi * sp / spokes
        x = cx + r * spacing * math.cos(angle)
        y = cy + r * spacing * math.sin(angle)
        # Pin the outermost ring so the web stays anchored on screen
        pinned = 1 if (r == rings or r == 1) else 0
        P.append([x, y, x, y, pinned])

# Build springs: [idx1, idx2, active, rest_length]
S = []

# Spoke connections (radial lines from center outward)
for sp in range(spokes):
    S.append([0, 1 + sp, 1])
    for r in range(1, rings):
        i1 = 1 + (r-1)*spokes + sp
        i2 = 1 + r*spokes + sp
        S.append([i1, i2, 1])

# Ring connections (concentric circles)
for r in range(1, rings+1):
    for sp in range(spokes):
        i1 = 1 + (r-1)*spokes + sp
        i2 = 1 + (r-1)*spokes + (sp+1)%spokes
        S.append([i1, i2, 1])

# Compute rest lengths
for sk in S:
    p1, p2 = P[sk[0]], P[sk[1]]
    sk.append(math.hypot(p2[0]-p1[0], p2[1]-p1[1]))

while True:
    if any(e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE for e in pygame.event.get()): exit()
    s.fill((0, 5, 10))
    mx, my = pygame.mouse.get_pos()
    md = pygame.mouse.get_pressed()

    for p in P:
        if not p[4]:
            if md[0] and math.hypot(p[0]-mx, p[1]-my) < 30: p[0], p[1] = mx, my
            vx, vy = max(-20, min(20, (p[0]-p[2])*0.99)), max(-20, min(20, (p[1]-p[3])*0.99))
            p[2], p[3], p[0], p[1] = p[0], p[1], p[0]+vx, p[1]+vy+0.05

    for _ in range(6):
        for sk in [k for k in S if k[2]]:
            p1, p2 = P[sk[0]], P[sk[1]]
            dx, dy = p2[0]-p1[0], p2[1]-p1[1]
            d = math.hypot(dx, dy) or 0.1
            rest = sk[3]
            if d > rest*3 or (md[2] and math.hypot((p1[0]+p2[0])/2-mx, (p1[1]+p2[1])/2-my) < 15):
                sk[2] = 0; continue
            f = (rest-d)/d*0.5
            if not p1[4]: p1[0]-=dx*f; p1[1]-=dy*f
            if not p2[4]: p2[0]+=dx*f; p2[1]+=dy*f

    for p1, p2, active, rest in [k for k in S if k[2]]:
        pygame.draw.line(s, (255, 20, 20), (P[p1][0], P[p1][1]), (P[p2][0], P[p2][1]), 2)

    pygame.display.flip()
    clock.tick(60)
