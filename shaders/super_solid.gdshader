shader_type spatial;
render_mode cull_back;
#include "res://shaders/super_tissue.gdshaderinc"

void fragment() {
#include "res://shaders/super_surface.gdshaderinc"
}
