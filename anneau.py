from solid import *
from solid.utils import *

SEGMENTS = 100

# PARAMÈTRES

thickness = 18
palm_radius = 40
finger_radius = 16
finger_offset = 30

center_hole_radius = 15
center_hole_offset = [0, -10]


# FORME 2D

def hand_ring_2d():

    outer = union()(
        circle(r=palm_radius),

        translate([-30, finger_offset])(circle(r=finger_radius + 10)),
        translate([-10, finger_offset + 4])(circle(r=finger_radius + 10)),
        translate([ 10, finger_offset + 4])(circle(r=finger_radius + 10)),
        translate([ 30, finger_offset])(circle(r=finger_radius + 10)),
    )

    holes = union()(
        translate([-30, finger_offset])(circle(r=finger_radius)),
        translate([-10, finger_offset + 4])(circle(r=finger_radius)),
        translate([ 10, finger_offset + 4])(circle(r=finger_radius)),
        translate([ 30, finger_offset])(circle(r=finger_radius)),

        # Trou central
        translate(center_hole_offset)(circle(r=center_hole_radius))
    )

    return difference()(outer, holes)


# EXTRUSION 3D

model = linear_extrude(
    height=thickness,
    convexity=10
)(hand_ring_2d())


# EXPORT SCAD

scad_render_to_file(
    model,
    filepath="anneau_main.scad",
    file_header=f"$fn = {SEGMENTS};"
)

print("Fichier anneau_main.scad généré")
