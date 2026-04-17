// servo_mount.scad
// Parametric holder for a micro servo.

length = 52;
width = 28;
height = 30;
wall_thickness = 3;
hole_diameter = 2.8;
mount_spacing = 38;

servo_length = 23;
servo_width = 13;
servo_height = 24;

module holder() {
    difference() {
        cube([length, width, height], center=true);

        // Servo body cavity
        cube([servo_length + 0.8, servo_width + 0.8, servo_height + 2], center=true);

        // Top opening
        translate([0, 0, height/2 - wall_thickness])
            cube([servo_length + 6, servo_width + 6, wall_thickness + 1], center=true);

        // Mounting holes in side ears
        for (x = [-mount_spacing/2, mount_spacing/2]) {
            translate([x, 0, -height/2 + wall_thickness])
                cylinder(h=wall_thickness + 1, d=hole_diameter, center=true, $fn=24);
        }
    }
}

holder();
