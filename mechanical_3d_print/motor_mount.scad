// motor_mount.scad
// Parametric motor bracket for a small DC motor.

length = 50;
width = 40;
height = 35;
wall_thickness = 4;
hole_diameter = 3.2;
mount_spacing = 25;

motor_diameter = 27;
motor_depth = 20;

module bracket() {
    difference() {
        cube([length, width, height], center=true);

        // Motor cavity
        translate([0, 0, 4])
            rotate([90, 0, 0])
                cylinder(h=width + 1, d=motor_diameter, center=true, $fn=64);

        // Open back
        translate([0, width/2, 0]) cube([motor_diameter + 8, width, motor_depth + 15], center=true);

        // Mounting holes
        for (x = [-mount_spacing/2, mount_spacing/2]) {
            translate([x, -width/2 + wall_thickness, -height/2 + 8])
                rotate([90, 0, 0])
                    cylinder(h=wall_thickness + 2, d=hole_diameter, center=true, $fn=24);
        }
    }
}

bracket();
