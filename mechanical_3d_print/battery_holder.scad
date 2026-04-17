// battery_holder.scad
// Parametric battery pocket with strap slots.

length = 80;
width = 42;
height = 26;
wall_thickness = 2.5;
hole_diameter = 3.0;
mount_spacing = 60;

slot_w = 5;
slot_h = 2.5;

module pocket() {
    difference() {
        cube([length, width, height], center=true);
        translate([0, 0, wall_thickness])
            cube([length - 2*wall_thickness, width - 2*wall_thickness, height], center=true);

        // Strap slots
        for (x = [-length/4, length/4]) {
            translate([x, 0, 0]) cube([slot_w, width + 1, slot_h], center=true);
        }

        // Mounting holes
        for (x = [-mount_spacing/2, mount_spacing/2]) {
            translate([x, 0, -height/2 + wall_thickness])
                cylinder(h=wall_thickness + 1, d=hole_diameter, center=true, $fn=28);
        }
    }
}

pocket();
