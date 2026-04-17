// electronics_mount.scad
// Parametric tray for PCB and electronics inside hull.

length = 120;
width = 80;
height = 14;
wall_thickness = 2.5;
hole_diameter = 3.0;
mount_spacing = 90;

pcb_length = 90;
pcb_width = 60;
standoff_h = 8;
standoff_d = 7;

module tray() {
    difference() {
        cube([length, width, height], center=true);
        translate([0, 0, wall_thickness])
            cube([length - 2*wall_thickness, width - 2*wall_thickness, height], center=true);
    }
}

module standoff(x, y) {
    translate([x, y, height/2 + standoff_h/2])
    difference() {
        cylinder(h=standoff_h, d=standoff_d, center=true, $fn=36);
        cylinder(h=standoff_h + 1, d=hole_diameter, center=true, $fn=24);
    }
}

tray();

// PCB standoffs (adjust to your board mounting pattern)
standoff(-pcb_length/2 + 8, -pcb_width/2 + 8);
standoff( pcb_length/2 - 8, -pcb_width/2 + 8);
standoff(-pcb_length/2 + 8,  pcb_width/2 - 8);
standoff( pcb_length/2 - 8,  pcb_width/2 - 8);

// Side mounting ears
for (x = [-mount_spacing/2, mount_spacing/2]) {
    translate([x, width/2 + 6, 0])
    difference() {
        cube([14, 12, 6], center=true);
        rotate([90, 0, 0]) cylinder(h=20, d=hole_diameter, center=true, $fn=28);
    }
}
