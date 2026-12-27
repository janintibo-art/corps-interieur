// Super HD (PC, Forward+). Shared by the whole-body and the cut variants.
#include "res://shaders/living.gdshaderinc"
// The surface grain is decorative: it is generic noise, not an anatomical detail.
uniform vec4 base_color : source_color = vec4(1.0);
uniform vec3 glow_color : source_color = vec3(0.0);
uniform float surface_roughness : hint_range(0.0, 1.0) = 0.5;
uniform float surface_specular : hint_range(0.0, 1.0) = 0.5;
uniform float moisture : hint_range(0.0, 1.0) = 0.0;
uniform float softness : hint_range(0.0, 1.0) = 0.0;
uniform float grain_size = 0.0016;
uniform float grain_depth : hint_range(0.0, 1.0) = 0.15;
uniform float mottling : hint_range(0.0, 1.0) = 0.10;
varying vec3 body_position;
varying vec3 body_normal;

float hash13(vec3 p) {
	p = fract(p * 0.1031);
	p += dot(p, p.zyx + 31.32);
	return fract((p.x + p.y) * p.z);
}

// Value noise in x, analytic gradient in yzw.
vec4 noise_gradient(vec3 x) {
	vec3 i = floor(x);
	vec3 w = fract(x);
	vec3 u = w * w * (3.0 - 2.0 * w);
	vec3 du = 6.0 * w * (1.0 - w);
	float a = hash13(i);
	float b = hash13(i + vec3(1.0, 0.0, 0.0));
	float c = hash13(i + vec3(0.0, 1.0, 0.0));
	float d = hash13(i + vec3(1.0, 1.0, 0.0));
	float e = hash13(i + vec3(0.0, 0.0, 1.0));
	float f = hash13(i + vec3(1.0, 0.0, 1.0));
	float g = hash13(i + vec3(0.0, 1.0, 1.0));
	float h = hash13(i + vec3(1.0, 1.0, 1.0));
	float k1 = b - a;
	float k2 = c - a;
	float k3 = e - a;
	float k4 = a - b - c + d;
	float k5 = a - c - e + g;
	float k6 = a - b - e + f;
	float k7 = -a + b + c - d + e - f - g + h;
	return vec4(a + k1 * u.x + k2 * u.y + k3 * u.z + k4 * u.x * u.y + k5 * u.y * u.z + k6 * u.z * u.x + k7 * u.x * u.y * u.z,
		du * vec3(k1 + k4 * u.y + k6 * u.z + k7 * u.y * u.z,
			k2 + k5 * u.z + k4 * u.x + k7 * u.z * u.x,
			k3 + k6 * u.x + k5 * u.y + k7 * u.x * u.y));
}

void vertex() {
	VERTEX = living(open_valve(VERTEX, UV, UV2));
	NORMAL = open_normal(NORMAL, COLOR);
	body_position = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	body_normal = normalize(MODEL_NORMAL_MATRIX * NORMAL);
}
