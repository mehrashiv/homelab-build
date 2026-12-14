"""3U 10-inch rack mount for 3x MeLE Quieter2 + their 3 power bricks, with side-fan cross-flow.
- Power tier (bottom): bricks (~70 x 29 x 49 mm standing, prongs to REAR), cord sockets plug on from
  behind, cords exit rear-panel notches with zip-tie anchors.
- PC tier (top): 3 PCs (131 x 81 x 18.3) flat on chamfered ledges, 7.8 mm air gaps, slide in from rear.
- Walls are slotted so air from a side fan crosses the rack. Solid faceplate.
- Split at x=30 into two parts bolted wall-to-wall. Print floor-down, no supports.
Also: side fan brackets (hang off a front post's side holes) + 120 mm fan guards.
Coords: X width (0 = rack centre), Y depth (0 = front face), Z height (0 = panel bottom).
"""
import manifold3d as m3d, numpy as np, trimesh

PANEL_W, PANEL_H, PANEL_T = 254.0, 132.5, 5.0          # 3U
HOLE_X = 236.525 / 2
HOLE_Z = [6.35 - 0.4, 2 * 44.45 + 38.1 - 0.4, 44.45 + 22.225 - 0.4]  # bottom, top, middle
SLOT_D, SLOT_LEN = 5.5, 4.0
WALL = 3.0
X_OUT_L, X_IN_L = -108.0, -105.0
SEAM = 30.0
X_SEAM_L, X_SEAM_R = 27.0, 33.0                        # seam double wall 27..30 | 30..33
X_IN_R, X_OUT_R = 105.0, 108.0
DEPTH = 150.0
FLOOR_T = 3.0

# PCs
PC_W, PC_D, PC_H = 131.0, 81.0, 18.3
COL0, COL1 = X_IN_L, X_SEAM_L                          # 132 mm column
TIERS = [61.4, 87.5, 113.6]                            # PC bottoms -> 7.8 mm gaps, top at 131.9
LEDGE_W, LEDGE_T, CHAMF = 5.0, 2.4, 5.0   # 45-degree chamfer
PC_REAR = PANEL_T + PC_D                               # 86
STOP_Y = PC_REAR + 2.0
PILOT, CLEAR = 2.6, 3.4

# Bricks (standing on long side, prongs on rear-facing large face)
BR_W, BR_D, BR_H = 70.0, 29.0, 49.0
RIB_H = 8.0
REAR_H = 53.0                                          # rear panel height (power tier only)

def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def cyl_x(x0, x1, y, z, d):
    return m3d.Manifold.cylinder(x1 - x0, d / 2, d / 2, 40).rotate([0, 90, 0]).translate([x0, y, z])
def cyl_y(y0, y1, x, z, d):
    return m3d.Manifold.cylinder(y1 - y0, d / 2, d / 2, 40).rotate([-90, 0, 0]).translate([x, y0, z])
def _ccw(pts):
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))
    return pts if a > 0 else pts[::-1]
def prism_xz(y0, y1, pts):
    return m3d.CrossSection([_ccw(pts)]).extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])
def union(parts):
    out = parts[0]
    for p in parts[1:]:
        out += p
    return out

def faceplate(x0, x1):
    p = box(x0, x1, 0, PANEL_T, 0, PANEL_H)
    for sx in (-1, 1):
        hx = sx * HOLE_X
        if x0 <= hx <= x1:
            for z in HOLE_Z:
                p -= union([cyl_y(-1, PANEL_T + 1, hx - SLOT_LEN / 2, z, SLOT_D),
                            cyl_y(-1, PANEL_T + 1, hx + SLOT_LEN / 2, z, SLOT_D),
                            box(hx - SLOT_LEN / 2, hx + SLOT_LEN / 2, -1, PANEL_T + 1, z - SLOT_D / 2, z + SLOT_D / 2)])
    return p

def wall_slots(x0, x1, y0, y1, z0, z1, w=6.0, pitch=10.0):
    """vertical slot vents through a wall spanning x0..x1 (cut along X)."""
    cuts = [box(x0 - 1, x1 + 1, y, y + w, z0, z1) for y in np.arange(y0, y1 - w + 0.01, pitch)]
    return union(cuts)

# Z bands for wall vents (between ledges) and Y ranges that keep screw/bolt areas solid
PC_BANDS = [(TIERS[0] + 1, TIERS[1] - LEDGE_T - CHAMF - 1),
            (TIERS[1] + 1, TIERS[2] - LEDGE_T - CHAMF - 1),
            (TIERS[2] + 1, PANEL_H - 3)]
PWR_BAND = (FLOOR_T + 4, TIERS[0] - LEDGE_T - CHAMF - 2)
Y_RANGES_PC = [(15, 80), (106, 140)]
Y_RANGE_PWR = (15, 140)

def vented_wall(x0, x1, seam_window=False):
    w = box(x0, x1, 0, DEPTH, 0, PANEL_H)
    for (z0, z1) in PC_BANDS:
        for (y0, y1) in Y_RANGES_PC:
            w -= wall_slots(x0, x1, y0, y1, z0, z1)
    if seam_window:   # big pass-through for brick B's DC cable + slots behind it
        w -= box(x0 - 1, x1 + 1, 6, 38, FLOOR_T + 1, PWR_BAND[1])
        w -= wall_slots(x0, x1, 46, Y_RANGE_PWR[1], *PWR_BAND)
    else:
        w -= wall_slots(x0, x1, *Y_RANGE_PWR, *PWR_BAND)
    return w

def ledges():
    out = []
    for zt in TIERS:
        for wall_x, sgn in ((COL0, 1), (COL1, -1)):
            xa, xb = sorted((wall_x, wall_x + sgn * LEDGE_W))
            out.append(box(xa, xb, PANEL_T, 100, zt - LEDGE_T, zt))
            zb = zt - LEDGE_T
            out.append(prism_xz(PANEL_T, 100, [(wall_x, zb), (wall_x + sgn * LEDGE_W, zb), (wall_x, zb - CHAMF)]))
    return union(out)

def rear_panel(x0, x1, notch_xs):
    p = box(x0, x1, DEPTH - 3, DEPTH, 0, REAR_H)
    for nx in notch_xs:
        p -= box(nx - 8, nx + 8, DEPTH - 4, DEPTH + 1, 12, REAR_H + 1)          # cord notch
        for zx in (nx - 13, nx + 10):                                          # zip-tie slots
            p -= box(zx, zx + 3, DEPTH - 4, DEPTH + 1, 14, 20)
    return p

# brick positions: A front-left (socket outboard), B front-right (socket outboard), C back-middle
A = (-105.0, -35.0, PANEL_T + 1)       # x0, x1, y0
B = (34.0, 104.0, PANEL_T + 1)
C = (-46.0, 24.0, 44.0)
CORD_X = {"A": -85.0, "B": 84.0, "C": 4.0}

def brick_ribs_left():
    ax0, ax1, ay = A
    cx0, cx1, cy = C
    r = [box(ax1, ax1 + 3, ay, ay + BR_D + 1, FLOOR_T, FLOOR_T + RIB_H),            # A inboard side
         box(-60, ax1 + 3, ay + BR_D + 1, ay + BR_D + 4, FLOOR_T, FLOOR_T + RIB_H),  # A rear (inboard half)
         box(cx0, cx1, cy - 3, cy, FLOOR_T, FLOOR_T + RIB_H),                        # C front
         box(cx0, cx0 + 26, cy + BR_D + 1, cy + BR_D + 4, FLOOR_T, FLOOR_T + RIB_H)] # C rear (non-socket end)
    return union(r)

def brick_ribs_right():
    bx0, bx1, by = B
    return box(bx0, bx0 + 26, by + BR_D + 1, by + BR_D + 4, FLOOR_T, FLOOR_T + RIB_H)  # B rear (inboard half)

BOLTS = [(10, 70), (10, 122), (100, 70), (100, 122), (42, 30), (145, 70), (145, 122), (145, 30)]

# ---------------- LEFT PART ----------------
L = faceplate(-PANEL_W / 2, SEAM)
L += box(X_IN_L, X_SEAM_L, 0, DEPTH, 0, FLOOR_T)
L += vented_wall(X_OUT_L, X_IN_L)
L += vented_wall(X_SEAM_L, SEAM, seam_window=True)
L += ledges()
L += brick_ribs_left()
L += rear_panel(X_OUT_L, SEAM, [CORD_X["A"], CORD_X["C"]])
for zt in TIERS:
    zc = zt + PC_H / 2
    L -= cyl_x(X_OUT_L - 1, X_IN_L + 1, STOP_Y, zc, PILOT)
    L -= cyl_x(X_SEAM_L - 1, SEAM + 0.01, STOP_Y, zc, PILOT)
for (y, z) in BOLTS:
    L -= cyl_x(X_SEAM_L - 6, SEAM + 0.01, y, z, CLEAR)

# ---------------- RIGHT PART ----------------
R = faceplate(SEAM, PANEL_W / 2)
R += box(X_SEAM_R, X_IN_R, 0, DEPTH, 0, FLOOR_T)
R += vented_wall(SEAM, X_SEAM_R, seam_window=True)
R += vented_wall(X_IN_R, X_OUT_R)
R += brick_ribs_right()
R += rear_panel(SEAM, X_OUT_R, [CORD_X["B"]])
for zt in TIERS:
    R -= cyl_x(SEAM - 0.01, X_SEAM_R + 1, STOP_Y, zt + PC_H / 2, CLEAR)
for (y, z) in BOLTS:
    R -= cyl_x(SEAM - 0.01, X_SEAM_R + 1, y, z, CLEAR)

# ---------------- FAN BRACKET (hangs off a front post's side face) ----------------
# local: u along rack depth (0 = post hole column), v height (same as panel Z), plate thickness t
FAN, FAN_HOLE, FAN_PITCH, FAN_OPEN = 120.0, 4.5, 105.0, 116.0
FU, FV = 70.0, PANEL_H / 2           # fan centre
BR_T, RIM = 5.0, 8.0
def fan_bracket():
    u0, u1 = -12.0, FU + FAN / 2 + 5
    p = box(u0, u1, 0, PANEL_H, 0, BR_T)                     # (u, v, t) mapped to (x, y, z) for printing
    p += box(u0, u1, 0, 5, 0, BR_T + RIM)                    # stiffening rims (inner side)
    p += box(u0, u1, PANEL_H - 5, PANEL_H, 0, BR_T + RIM)
    p += box(u1 - 5, u1, 0, PANEL_H, 0, BR_T + RIM)
    p -= m3d.Manifold.cylinder(BR_T + RIM + 2, FAN_OPEN / 2, FAN_OPEN / 2, 96).translate([FU, FV, -1])
    for du in (-FAN_PITCH / 2, FAN_PITCH / 2):
        for dv in (-FAN_PITCH / 2, FAN_PITCH / 2):
            p -= m3d.Manifold.cylinder(BR_T + RIM + 2, FAN_HOLE / 2, FAN_HOLE / 2, 32).translate([FU + du, FV + dv, -1])
    for z in HOLE_Z:                                         # post screw slots (+/-1.5 mm along u)
        for du in (-1.5, 1.5):
            p -= m3d.Manifold.cylinder(BR_T + RIM + 2, SLOT_D / 2, SLOT_D / 2, 32).translate([du, z, -1])
        p -= box(-1.5, 1.5, z - SLOT_D / 2, z + SLOT_D / 2, -1, BR_T + RIM + 1)
    return p

def fan_guard():
    s, t = 124.0, 3.0
    g = box(-s / 2, s / 2, -s / 2, s / 2, 0, t)
    g -= m3d.Manifold.cylinder(t + 2, 58, 58, 96).translate([0, 0, -1])
    for r in (16, 30, 44):
        g += m3d.Manifold.cylinder(t, r + 1.2, r + 1.2, 96) - m3d.Manifold.cylinder(t + 2, r - 1.2, r - 1.2, 96).translate([0, 0, -1])
    g += m3d.Manifold.cylinder(t, 8, 8, 48)
    for a in (0, 45, 90, 135):
        g += box(-58.5, 58.5, -1.2, 1.2, 0, t).rotate([0, 0, a])
    g = g ^ box(-s / 2, s / 2, -s / 2, s / 2, 0, t)
    for dx in (-FAN_PITCH / 2, FAN_PITCH / 2):
        for dy in (-FAN_PITCH / 2, FAN_PITCH / 2):
            g -= m3d.Manifold.cylinder(t + 2, FAN_HOLE / 2, FAN_HOLE / 2, 32).translate([dx, dy, -1])
    return g

def to_tm(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(np.array(mesh.vert_properties)[:, :3], np.array(mesh.tri_verts))

def export(m, name):
    b = m.bounding_box()
    tm = to_tm(m.translate([-b[0], -b[1], -b[2]]))
    tm.export(name)
    print(f"{name:44s} {tm.extents.round(1)}  watertight={tm.is_watertight}  vol={tm.volume/1000:.0f} cm3")
    return tm

if __name__ == "__main__":
    export(L, "MeLE_3U_left_part.stl")
    export(R, "MeLE_3U_right_part.stl")
    fb = fan_bracket()
    export(fb, "Fan_bracket_A.stl")
    export(fb.mirror([1, 0, 0]), "Fan_bracket_B_mirrored.stl")
    export(fan_guard(), "Fan_guard_120mm.stl")
    to_tm(L + R).export("mele3u_assembled.stl")
