	vec3 outward = normalize(body_normal) * (FRONT_FACING ? 1.0 : -1.0);
	vec3 sample_at = body_position / grain_size;
	// The grain fades out before it becomes smaller than a pixel.
	float footprint = max(length(dFdx(sample_at)), length(dFdy(sample_at)));
	float fine = grain_depth * (1.0 - smoothstep(0.25, 0.9, footprint));
	vec3 slope = noise_gradient(sample_at).yzw * fine;
	slope += noise_gradient(sample_at * 0.31).yzw * grain_depth * 0.6 * (1.0 - smoothstep(0.8, 2.6, footprint));
	slope -= outward * dot(slope, outward);
	NORMAL = normalize((VIEW_MATRIX * vec4(normalize(outward - slope), 0.0)).xyz);
	float tone = noise_gradient(body_position * 55.0).x * 0.65 + noise_gradient(body_position * 190.0).x * 0.35;
	ALBEDO = base_color.rgb * (1.0 + (tone - 0.5) * 2.0 * mottling);
	ROUGHNESS = clamp(surface_roughness + (tone - 0.5) * 0.12, 0.05, 1.0);
	SPECULAR = surface_specular;
	CLEARCOAT = moisture;
	CLEARCOAT_ROUGHNESS = 0.28;
	SSS_STRENGTH = softness;
	EMISSION = glow_color;
