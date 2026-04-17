// lid_cover.scad
// Parametric electronics compartment cover (print in PETG/transparent resin if needed).

length = 140;
width = 95;
height = 8;
wall_thickness = 2;
hole_diameter = 3.2;
mount_spacing = 120;

lip_depth = 3;
lip_offset = 2.5;

module cover_plate() {
    difference() {
        cube([length, width, height], center=true);

        // Lighten center area
        translate([0, 0, 0.8])
            cube([length - 2*wall_thickness, width - 2*wall_thickness, height], center=true);

        // Corner bolt holes
        for (x = [-mount_spacing/2, mount_spacing/2])
            for (y = [-(width-12)/2, (width-12)/2])
                translate([x, y, 0])
                    cylinder(h=height + 1, d=hole_diameter, center=true, $fn=26);
    }
}

module inner_lip() {
    translate([0, 0, -height/2 + lip_depth/2])
    difference() {
        cube([length - 2*lip_offset, width - 2*lip_offset, lip_depth], center=true);
        cube([length - 2*lip_offset - 2*wall_thickness, width - 2*lip_offset - 2*wall_thickness, lip_depth + 1], center=true);
    }
}

cover_plate();
inner_lip();
