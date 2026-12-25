shader_type spatial;
render_mode cull_disabled;
#include "res://shaders/super_tissue.gdshaderinc"
// Geometric clipping plane, as in anatomical_cut.gdshader: no cut-face tissue is invented.
uniform vec3 cut_normal = vec3(1.0, 0.0, 0.0);
uniform float cut_distance = 0.0;

void fragment() {
	if (dot(cut_normal, body_position) > cut_distance) {
		discard;
	}
#include "res://shaders/super_surface.gdshaderinc"
	if (!FRONT_FACING) {
		// The inside of an open surface reads as a hollow.
		ALBEDO *= 0.55;
		CLEARCOAT = 0.0;
	}
}
