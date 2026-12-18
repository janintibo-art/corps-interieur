extends RefCounted
## Local study preferences and anatomy quiz generation. No network access.

var favorites: Dictionary = {}
var save_path: String = "user://study_v8.cfg"

func load_favorites():
	favorites.clear()
	var cfg := ConfigFile.new()
	if cfg.load(save_path) != OK: return
	var saved: Variant = cfg.get_value("study", "favorites", [])
	if saved is Array or saved is PackedStringArray:
		for id in saved:
			if id is String and not id.is_empty():
				favorites[id] = true

func toggle_favorite(id: String) -> bool:
	if id.is_empty(): return false
	var previous := favorites.duplicate()
	if favorites.has(id): favorites.erase(id)
	else: favorites[id] = true
	var cfg := ConfigFile.new()
	cfg.set_value("study", "favorites", favorites.keys())
	var tmp: String = save_path + ".tmp"
	if cfg.save(tmp) != OK:
		favorites = previous
		return false
	if DirAccess.rename_absolute(ProjectSettings.globalize_path(tmp),ProjectSettings.globalize_path(save_path)) != OK:
		favorites = previous
		DirAccess.remove_absolute(ProjectSettings.globalize_path(tmp))
		return false
	return true

func question_bank(atlas, system: String, region: String, limit: int = 10) -> Array:
	var pool: Array = []
	var names := {}
	for p in atlas.catalog:
		if not atlas.groups.has(p.id) or not atlas.is_source(p.id): continue
		if system != "" and p.system != system: continue
		if not atlas.matches_region(p.id,region): continue
		if names.has(p.name): continue
		names[p.name] = true
		pool.append(p)
	if pool.size() < 4: return []
	pool.shuffle()
	var result: Array = []
	for p in pool:
		var peers: Array = []
		var other: Array = []
		for q in pool:
			if q.id == p.id: continue
			if q.system == p.system: peers.append(q.id)
			else: other.append(q.id)
		peers.shuffle()
		other.shuffle()
		peers.append_array(other)
		var options := [p.id, peers[0], peers[1], peers[2]]
		options.shuffle()
		result.append({"id": p.id, "options": options})
		if result.size() >= limit: break
	return result
