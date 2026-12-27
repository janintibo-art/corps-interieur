shader_type spatial;
render_mode cull_disabled;
#include "res://shaders/living.gdshaderinc"

// This is a geometric clipping plane, not a medical cross-section.
// No fictitious cut-face tissue is generated.
uniform vec4 base_color : source_color = vec4(1.0);
uniform vec3 glow_color : source_color = vec3(0.0);
uniform float surface_roughness : hint_range(0.0, 1.0) = 0.65;
uniform vec3 cut_normal = vec3(1.0, 0.0, 0.0);
uniform float cut_distance = 0.0;
varying vec3 world_position;

void vertex() {
	VERTEX = living(open_valve(VERTEX, UV, UV2));
	NORMAL = open_normal(NORMAL, COLOR);
	world_position = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	if (dot(cut_normal, world_position) > cut_distance) {
		discard;
	}
	ALBEDO = base_color.rgb;
	ROUGHNESS = surface_roughness;
	EMISSION = glow_color;
}
