"""10-inch 2U rack mount: 3x MeLE Quieter2 (131 x 81 x 18.3 mm) stacked flat + power-brick bay.
Solid vented faceplate; PCs slide in from the REAR (I/O edge at the back) onto side ledges.
Split at the column/bay wall into two parts bolted wall-to-wall. Both print flat (floor on bed).
Coords: X width (0 = rack centre), Y depth (0 = front face), Z height (0 = panel bottom).
"""
import manifold3d as m3d, numpy as np, trimesh

PC_W, PC_D, PC_H = 131.0, 81.0, 18.3
PANEL_W, PANEL_H, PANEL_T = 254.0, 88.1, 5.0
HOLE_X, HOLE_Z = 236.525 / 2, [6.35 - 0.4, 82.55 - 0.4]
SLOT_D, SLOT_LEN = 5.5, 4.0
WALL = 3.0
COL_IN0, COL_IN1 = -105.0, 27.0            # 132 mm inner (131 + 1 clearance)
SEAM = COL_IN1 + WALL                      # 30: split plane
BAY_IN0, BAY_IN1 = SEAM + WALL, 105.0      # 72 mm inner bay
OUT_R = BAY_IN1 + WALL                     # 108
COL_DEPTH, BAY_DEPTH = 100.0, 150.0
TIERS = [6.0, 34.5, 63.0]                  # PC bottom faces (10.2 mm air between PCs)
LEDGE_W, LEDGE_T = 5.0, 2.4
PC_REAR = PANEL_T + PC_D                   # 86
STOP_Y = PC_REAR + 2.0                     # M3 stop screw axis, 0.5 mm behind PC
PILOT, CLEAR = 2.6, 3.4

def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def cyl_x(x0, x1, y, z, d):
    return m3d.Manifold.cylinder(x1 - x0, d / 2, d / 2, 40).rotate([0, 90, 0]).translate([x0, y, z])
def cyl_y(y0, y1, x, z, d):
    return m3d.Manifold.cylinder(y1 - y0, d / 2, d / 2, 40).rotate([-90, 0, 0]).translate([x, y0, z])
def prism_yz(x0, x1, pts):  # triangle/polygon in (y,z), extruded along X
    cs = m3d.CrossSection([pts])
    return cs.extrude(x1 - x0).rotate([90, 0, 90]).translate([x0, 0, 0])

def prism_xz(y0, y1, pts):  # polygon in (x,z), extruded along Y
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))
    if a < 0:
        pts = pts[::-1]
    cs = m3d.CrossSection([pts])
    return cs.extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])

def faceplate(x0, x1):
    p = box(x0, x1, 0, PANEL_T, 0, PANEL_H)
    for sx in (-1, 1):
        if x0 <= sx * HOLE_X <= x1:
            for z in HOLE_Z:
                for dx in (-SLOT_LEN / 2, SLOT_LEN / 2):
                    p -= cyl_y(-1, PANEL_T + 1, sx * HOLE_X + dx, z, SLOT_D)
                p -= box(sx * HOLE_X - SLOT_LEN / 2, sx * HOLE_X + SLOT_LEN / 2, -1, PANEL_T + 1, z - SLOT_D / 2, z + SLOT_D / 2)
    return p

def vents(x0, x1, z0, z1, pitch=7.0, w=3.5):  # vertical slots: print without bridging
    out = None
    for x in np.arange(x0 + w, x1 - w, pitch):
        s = box(x, x + w, -1, PANEL_T + 1, z0, z1)
        out = s if out is None else out + s
    return out

# ---------------- LEFT PART: faceplate + PC column ----------------
L = faceplate(-PANEL_W / 2, SEAM)
L -= vents(COL_IN0 + 4, COL_IN1 - 4, 10, 78)
L += box(COL_IN0 - WALL, COL_IN0, 0, COL_DEPTH, 0, PANEL_H)          # outer wall
L += box(COL_IN1, SEAM, 0, COL_DEPTH, 0, PANEL_H)                    # seam wall
floor = box(COL_IN0, COL_IN1, 0, COL_DEPTH, 0, 2.4)
floor -= box(COL_IN0 + 8, -42, 14, COL_DEPTH - 8, -1, 5)              # open floor for bottom plate airflow
floor -= box(-36, COL_IN1 - 8, 14, COL_DEPTH - 8, -1, 5)
L += floor
for i, zt in enumerate(TIERS):
    for (xa, xb, sgn) in ((COL_IN0, COL_IN0 + LEDGE_W, 1), (COL_IN1 - LEDGE_W, COL_IN1, -1)):
        if i == 0:
            L += box(xa, xb, PANEL_T, COL_DEPTH, 0, zt)
        else:
            L += box(xa, xb, PANEL_T, COL_DEPTH, zt - LEDGE_T, zt)
            # 45-degree chamfer under ledge so it prints without support
            wall_x = COL_IN0 if sgn == 1 else COL_IN1
            zb = zt - LEDGE_T
            L += prism_xz(PANEL_T, COL_DEPTH, [(wall_x, zb), (wall_x + sgn * LEDGE_W, zb), (wall_x, zb - LEDGE_W)])
    # rear stop screw holes (pilot in column walls)
    zc = zt + PC_H / 2
    L -= cyl_x(COL_IN0 - WALL - 1, COL_IN0 + 1, STOP_Y, zc, PILOT)
    L -= cyl_x(COL_IN1 - 1, SEAM + 0.01, STOP_Y, zc, PILOT)

# ---------------- RIGHT PART: faceplate + brick bay ----------------
R = faceplate(SEAM, PANEL_W / 2)
R -= vents(BAY_IN0 + 4, BAY_IN1 - 4, 10, 78)
R += box(SEAM, BAY_IN0, 0, COL_DEPTH, 0, PANEL_H)                    # seam wall (full height)
R += box(SEAM, BAY_IN0, COL_DEPTH, BAY_DEPTH, 0, 40)                 # seam wall continues low
R += box(BAY_IN1, OUT_R, 0, BAY_DEPTH, 0, 40)                        # outer wall
R += prism_yz(BAY_IN1, OUT_R, [(PANEL_T, 40), (PANEL_T + 45, 40), (PANEL_T, PANEL_H)])  # gusset
bfloor = box(BAY_IN0, BAY_IN1, 0, BAY_DEPTH, 0, 3)
for yc in (35, 80, 125):                                             # velcro strap slots (20 mm straps)
    for xs in (BAY_IN0 + 3, BAY_IN1 - 6):
        bfloor -= box(xs, xs + 3, yc - 12.5, yc + 12.5, -1, 4)
    bfloor -= box(BAY_IN0 + 14, BAY_IN1 - 14, yc - 14, yc - 8, -1, 4)  # small vents between straps
R += bfloor
R += box(SEAM, OUT_R, BAY_DEPTH - 3, BAY_DEPTH, 0, 10)               # rear lip so bricks can't slide out
for i, zt in enumerate(TIERS):                                       # stop screws pass through seam walls
    R -= cyl_x(SEAM - 0.01, BAY_IN0 + 1, STOP_Y, zt + PC_H / 2, CLEAR)

# ---------------- seam bolts (M3, wall to wall) ----------------
for (y, z) in ((25, 28.5), (25, 57), (25, 84), (60, 28.5), (60, 57), (95, 28.5)):
    L -= cyl_x(COL_IN1 - 1, SEAM + 0.01, y, z, CLEAR)
    R -= cyl_x(SEAM - 0.01, BAY_IN0 + 1, y, z, CLEAR)

def to_tm(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(np.array(mesh.vert_properties)[:, :3], np.array(mesh.tri_verts))

for name, part in (("left_pc_column", L), ("right_power_bay", R)):
    b = part.bounding_box()
    tm = to_tm(part.translate([-b[0], -b[1], -b[2]]))
    tm.export(f"MeLE_x3_2U_{name}.stl")
    print(name, tm.extents.round(1), "watertight", tm.is_watertight, "vol cm3", round(tm.volume / 1000, 1))
to_tm(L + R).export("mele_assembled.stl")
