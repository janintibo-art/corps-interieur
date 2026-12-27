// V33. Heartbeat and breathing, computed for each vertex in body coordinates (metres).
// A simplified, slightly enlarged teaching motion, not a measurement or a simulation.
// The same field moves every part, so neighbours keep touching each other.
global uniform float living_breath;    // 0 = end of expiration, 1 = end of a quiet inspiration
global uniform vec2 living_beat;       // contraction of the ventricles, of the atria
global uniform vec4 living_heart_base; // middle of the two inlet valves, distance to the apex
global uniform vec4 living_heart_axis; // direction of the apex, distance to the roof of the atria
global uniform vec4 living_trunk;      // heights: top of the lungs, dome, foot of the diaphragm, belly
global uniform vec4 living_chest;      // front of the spine, front and side of the chest, heart radius
global uniform vec2 living_valves;     // V36, opening of the inlet valves, of the outlet valves
// x: 0 wall of the trunk, 1 organ, 2 vessel held by the spine, 3 diaphragm. y: 1 if it beats, 2 inlet valve, 3 outlet valve.
uniform vec2 living_role = vec2(-1.0, 0.0);

vec3 heartbeat(vec3 p) {
	vec3 axis = living_heart_axis.xyz;
	float apex = living_heart_base.w;
	float roof = living_heart_axis.w;
	vec3 from_base = p - living_heart_base.xyz;
	float s = dot(from_base, axis);
	vec3 across = from_base - axis * s;
	float ventricle = smoothstep(0.0, 0.45 * apex, s);
	float atrium = smoothstep(0.0, 0.5 * roof, -s) * (1.0 - smoothstep(roof, 1.5 * roof, -s));
	// The apex hardly moves: the floor of the atria is pulled down towards it.
	float pull = s > 0.0 ? clamp(1.0 - s / apex, 0.0, 1.0) : clamp(1.0 + s / (1.5 * roof), 0.0, 1.0);
	float squeeze = 0.13 * living_beat.x * ventricle + (0.12 * living_beat.y - 0.05 * living_beat.x) * atrium;
	vec3 move = axis * pull * (0.012 * living_beat.x - 0.003 * living_beat.y) - across * squeeze + cross(axis, across) * 0.10 * living_beat.x * ventricle;
	return p + move * (1.0 - smoothstep(1.1, 1.7, length(across) / living_chest.w));
}

vec3 breathing(vec3 p) {
	float top = living_trunk.x;
	float dome = living_trunk.y;
	float belly = living_trunk.w;
	float front = smoothstep(living_chest.x, living_chest.y, p.z);
	float side = smoothstep(0.25 * living_chest.z, living_chest.z, abs(p.x));
	float wall = smoothstep(belly, mix(belly, dome, 0.55), p.y) * (1.0 - smoothstep(top - 0.02, top + 0.08, p.y));
	float down = p.y > dome ? 1.0 - smoothstep(dome, top, p.y) : smoothstep(belly - 0.08, dome, p.y);
	if (living_role.x < 0.5) down = 0.0;
	else if (living_role.x > 2.5) down = smoothstep(mix(living_trunk.z, dome, 0.3), dome, p.y);
	else if (living_role.x > 1.5) down *= smoothstep(living_chest.x + 0.02, living_chest.x + 0.07, p.z);
	return p + living_breath * (wall * vec3(sign(p.x) * 0.009 * side, 0.007 * front, 0.013 * front) - vec3(0.0, 0.018 * down, 0.0));
}

float valve_opening() {
	return living_role.y > 2.5 ? living_valves.y : (living_role.y > 1.5 ? living_valves.x : 0.0);
}

// The valves are modelled closed. scripts/build_valves.py stores the way to the open position
// in the two texture coordinates (metres x 20), and the normal of the open valve in the colour.
vec3 open_valve(vec3 p, vec2 uv, vec2 uv2) {
	return p + vec3(uv, uv2.x) * valve_opening() / 20.0;
}

vec3 open_normal(vec3 normal, vec4 color) {
	float opening = valve_opening();
	return opening > 0.0 ? normalize(mix(normal, color.rgb * 2.0 - 1.0, opening)) : normal;
}

vec3 living(vec3 p) {
	if (living_role.x < -0.5) return p;
	if (living_role.y > 0.5) p = heartbeat(p);
	return breathing(p);
}
