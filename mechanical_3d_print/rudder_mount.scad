// rudder_mount.scad
// Rudder tube support and tiller arm support concept.

length = 55;
width = 30;
height = 35;
wall_thickness = 3;
hole_diameter = 3.0;
mount_spacing = 24;

shaft_diameter = 4.2;
tube_outer_diameter = 9;

module base_block() {
    difference() {
        cube([length, width, wall_thickness], center=true);
        for (x = [-mount_spacing/2, mount_spacing/2]) {
            translate([x, 0, 0]) cylinder(h=wall_thickness + 1, d=hole_diameter, center=true, $fn=24);
        }
    }
}

module tube_support() {
    translate([0, 0, height/2])
    difference() {
        cylinder(h=height, d=tube_outer_diameter + 6, center=true, $fn=56);
        cylinder(h=height + 1, d=tube_outer_diameter, center=true, $fn=56);
        cylinder(h=height + 1, d=shaft_diameter, center=true, $fn=48);
    }
}

base_block();
tube_support();
