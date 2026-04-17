// boat_hull.scad
// Simple parametric hull concept for 3D printing.
// Change parameters below to fit your project dimensions.

length = 420;
width = 160;
height = 70;
wall_thickness = 3;
hole_diameter = 3.2;
mount_spacing = 80;

// Export: F6 render, then File -> Export -> Export as STL.

module hull_shell() {
    difference() {
        // Outer body
        scale([1.0, 1.0, 0.65])
            hull() {
                translate([-length/2 + 20, 0, 0]) sphere(r=width/2);
                translate([ length/2 - 20, 0, 0]) sphere(r=width/2);
            }

        // Inner cavity
        translate([0, 0, wall_thickness])
        scale([1.0, 1.0, 0.64])
            hull() {
                translate([-length/2 + 24, 0, 0]) sphere(r=width/2 - wall_thickness);
                translate([ length/2 - 24, 0, 0]) sphere(r=width/2 - wall_thickness);
            }

        // Flatten bottom for stable print orientation
        translate([0, 0, -width]) cube([length * 2, width * 2, width * 2], center=true);
    }
}

module deck_mount_holes() {
    for (x = [-mount_spacing, 0, mount_spacing]) {
        translate([x, 0, height - 5])
            rotate([90, 0, 0])
                cylinder(h=width, d=hole_diameter, center=true, $fn=32);
    }
}

difference() {
    translate([0, 0, height * 0.5]) hull_shell();
    deck_mount_holes();
}
