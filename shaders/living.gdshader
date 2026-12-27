shader_type spatial;
#include "res://shaders/living.gdshaderinc"
// Same look as the plain material of the atlas, with the motion of living.gdshaderinc.
uniform vec4 base_color : source_color = vec4(1.0);
uniform vec3 glow_color : source_color = vec3(0.0);
uniform float surface_roughness : hint_range(0.0, 1.0) = 0.65;

void vertex() {
	VERTEX = living(open_valve(VERTEX, UV, UV2));
	NORMAL = open_normal(NORMAL, COLOR);
}

void fragment() {
	ALBEDO = base_color.rgb;
	ROUGHNESS = surface_roughness;
	EMISSION = glow_color;
}
