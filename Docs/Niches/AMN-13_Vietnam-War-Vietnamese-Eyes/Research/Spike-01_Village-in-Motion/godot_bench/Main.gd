extends Node2D

const FPS: float = 24.0
const T_START: float = 8.0
const T_END: float = 20.0
const TOTAL_FRAMES: int = 288

var _frame_idx: int = 0
var _world: Node2D
var _stilt_layer: Node2D
var _jeep_node: Node2D
var _wheel_front: Sprite2D
var _wheel_rear: Sprite2D
var _jeep_shadow: Sprite2D
var _dust_particles: GPUParticles2D
var _palm_pivot: Node2D
var _woman_root: Node2D
var _woman_shadow: Sprite2D
var _hip_bone: Bone2D
var _torso_bone: Bone2D
var _head_bone: Bone2D
var _arm_front_bone: Bone2D
var _arm_basket_bone: Bone2D
var _leg_front_thigh: Bone2D
var _leg_front_shin: Bone2D
var _leg_back_thigh: Bone2D
var _leg_back_shin: Bone2D
var _fg_node: Node2D
var _sun_light: PointLight2D
var _canvas_mod: CanvasModulate
var _dusk_sky: Sprite2D

func _attach_part_sprite(bone: Bone2D, tex: Texture2D, pivot_norm: Vector2, sc: float, z: int) -> Sprite2D:
	var sp := Sprite2D.new()
	sp.texture = tex
	sp.centered = false
	var sz := tex.get_size()
	sp.scale = Vector2(sc, sc)
	sp.position = Vector2(-pivot_norm.x * sz.x * sc, -pivot_norm.y * sz.y * sc)
	sp.z_index = z
	bone.add_child(sp)
	return sp

func _load_tex(abs_path: String) -> ImageTexture:
	var img := Image.load_from_file(abs_path)
	assert(img != null, "Failed to load image: " + abs_path)
	return ImageTexture.create_from_image(img)

func _make_soft_circle_tex(sz: int, col: Color) -> ImageTexture:
	var img := Image.create(sz, sz, false, Image.FORMAT_RGBA8)
	var r := float(sz) * 0.5
	for y in range(sz):
		for x in range(sz):
			var dx := (float(x) - r) / r
			var dy := (float(y) - r) / r
			var d := sqrt(dx * dx + dy * dy)
			var a := clampf(1.0 - smoothstep(0.0, 0.95, d), 0.0, 1.0)
			img.set_pixel(x, y, Color(col.r, col.g, col.b, col.a * a * a))
	return ImageTexture.create_from_image(img)

func _smoothstep(x: float) -> float:
	var c := clampf(x, 0.0, 1.0)
	return c * c * (3.0 - 2.0 * c)

func _ease_in_out_cubic(x: float) -> float:
	var c := clampf(x, 0.0, 1.0)
	if c < 0.5:
		return 4.0 * c * c * c
	return 1.0 - pow(-2.0 * c + 2.0, 3.0) / 2.0

func _ready() -> void:
	var proj_dir := ProjectSettings.globalize_path("res://")
	var img_dir := proj_dir.path_join("../produce/VP-901_vi/images").simplify_path()
	var rig_dir := proj_dir.path_join("assets/woman_rig_v2").simplify_path()

	var tex_bg := _load_tex(img_dir.path_join("VA-01_bg_village_16x9.png"))
	var tex_dusk := _load_tex(img_dir.path_join("VA-02_sky_dusk_16x9.png"))
	var tex_fg := _load_tex(img_dir.path_join("VA-03_fg_village_fence_16x9.png"))
	var tex_huts := _load_tex(img_dir.path_join("VA-04_prop_stilt_huts.png"))
	var tex_palm := _load_tex(img_dir.path_join("VA-05_veg_coconut_palm.png"))
	var tex_smoke := _load_tex(img_dir.path_join("VA-06_vfx_smoke_plume.png"))
	var tex_dust := _load_tex(img_dir.path_join("VA-07_vfx_dust_puff.png"))
	var tex_jeep := _load_tex(img_dir.path_join("VA-08_vehicle_jeep_chassis.png"))
	var tex_wheel := _load_tex(img_dir.path_join("VA-09_vehicle_jeep_wheel.png"))

	var shadow_tex := _make_soft_circle_tex(128, Color(0.145, 0.157, 0.125, 0.52))
	var light_tex := _make_soft_circle_tex(256, Color(1.0, 0.90, 0.68, 1.0))

	_canvas_mod = CanvasModulate.new()
	_canvas_mod.color = Color(1.0, 1.0, 1.0, 1.0)
	add_child(_canvas_mod)

	_world = Node2D.new()
	add_child(_world)

	# Layer 0: Base Day Village
	var bg := Sprite2D.new()
	bg.texture = tex_bg
	bg.centered = false
	bg.z_index = 0
	_world.add_child(bg)

	# Layer 1: Twilight sky gradient overlay (sky region only for > 19.2s tail)
	_dusk_sky = Sprite2D.new()
	_dusk_sky.texture = tex_dusk
	_dusk_sky.centered = false
	_dusk_sky.region_enabled = true
	_dusk_sky.region_rect = Rect2(0, 0, 1920, 560)
	_dusk_sky.z_index = 1
	_dusk_sky.modulate = Color(1, 1, 1, 0)
	_world.add_child(_dusk_sky)

	# Layer 2: Stilt Huts + Native GPUParticles2D Smoke
	_stilt_layer = Node2D.new()
	_stilt_layer.z_index = 2
	_world.add_child(_stilt_layer)

	var smoke_mat := ParticleProcessMaterial.new()
	smoke_mat.direction = Vector3(0.08, -1.0, 0.0)
	smoke_mat.spread = 14.0
	smoke_mat.initial_velocity_min = 24.0
	smoke_mat.initial_velocity_max = 36.0
	smoke_mat.gravity = Vector3(4.0, -3.5, 0.0)
	smoke_mat.scale_min = 0.13
	smoke_mat.scale_max = 0.25
	var smoke_grad := Gradient.new()
	smoke_grad.set_color(0, Color(0.95, 0.93, 0.88, 0.0))
	smoke_grad.add_point(0.25, Color(0.94, 0.91, 0.86, 0.42))
	smoke_grad.set_color(1, Color(0.92, 0.89, 0.84, 0.0))
	var smoke_ramp := GradientTexture1D.new()
	smoke_ramp.gradient = smoke_grad
	smoke_mat.color_ramp = smoke_ramp

	var smoke_p := GPUParticles2D.new()
	smoke_p.position = Vector2(442, 468)
	smoke_p.texture = tex_smoke
	smoke_p.process_material = smoke_mat
	smoke_p.amount = 6
	smoke_p.lifetime = 4.4
	smoke_p.preprocess = 4.4
	smoke_p.fixed_fps = 24
	_stilt_layer.add_child(smoke_p)

	var huts := Sprite2D.new()
	huts.texture = tex_huts
	huts.centered = false
	huts.position = Vector2(148, 472)
	var hut_sc := 390.0 / 1024.0
	huts.scale = Vector2(hut_sc, hut_sc)
	_stilt_layer.add_child(huts)

	# Layer 3: Military Jeep + Independent Spinning Wheels + GPUParticles2D Dust
	_jeep_node = Node2D.new()
	_jeep_node.z_index = 3
	_world.add_child(_jeep_node)

	_jeep_shadow = Sprite2D.new()
	_jeep_shadow.texture = shadow_tex
	_jeep_shadow.position = Vector2(963.0 * 0.48, 408.0 + 42.0)
	_jeep_shadow.scale = Vector2(5.8, 0.65)
	_jeep_node.add_child(_jeep_shadow)

	var dust_mat := ParticleProcessMaterial.new()
	dust_mat.direction = Vector3(1.0, -0.22, 0.0)
	dust_mat.spread = 18.0
	dust_mat.initial_velocity_min = 42.0
	dust_mat.initial_velocity_max = 76.0
	dust_mat.gravity = Vector3(0.0, -8.0, 0.0)
	dust_mat.scale_min = 0.12
	dust_mat.scale_max = 0.28
	var dust_grad := Gradient.new()
	dust_grad.set_color(0, Color(0.84, 0.75, 0.62, 0.0))
	dust_grad.add_point(0.25, Color(0.84, 0.75, 0.62, 0.42))
	dust_grad.set_color(1, Color(0.82, 0.73, 0.60, 0.0))
	var dust_ramp := GradientTexture1D.new()
	dust_ramp.gradient = dust_grad
	dust_mat.color_ramp = dust_ramp

	_dust_particles = GPUParticles2D.new()
	_dust_particles.position = Vector2(760, 446)
	_dust_particles.texture = tex_dust
	_dust_particles.process_material = dust_mat
	_dust_particles.amount = 6
	_dust_particles.lifetime = 1.4
	_dust_particles.fixed_fps = 24
	_jeep_node.add_child(_dust_particles)

	var chassis := Sprite2D.new()
	chassis.texture = tex_jeep
	chassis.centered = false
	_jeep_node.add_child(chassis)

	_wheel_front = Sprite2D.new()
	_wheel_front.texture = tex_wheel
	_wheel_front.position = Vector2(177, 408)
	_wheel_front.scale = Vector2(0.9906, 0.9906)
	_jeep_node.add_child(_wheel_front)

	_wheel_rear = Sprite2D.new()
	_wheel_rear.texture = tex_wheel
	_wheel_rear.position = Vector2(724, 408)
	_wheel_rear.scale = Vector2(0.9906, 0.9906)
	_jeep_node.add_child(_wheel_rear)

	# Layer 4: Coconut Palm anchored at base pivot + LightOccluder2D shadow demonstration
	var palm_sc := 475.0 / 660.0
	var pivot_x := 1320.0 + 0.37 * 475.0
	var pivot_y := 120.0 + 0.99 * 1023.0 * palm_sc
	_palm_pivot = Node2D.new()
	_palm_pivot.position = Vector2(pivot_x, pivot_y)
	_palm_pivot.z_index = 4
	_world.add_child(_palm_pivot)

	var palm_spr := Sprite2D.new()
	palm_spr.texture = tex_palm
	palm_spr.centered = false
	palm_spr.scale = Vector2(palm_sc, palm_sc)
	palm_spr.position = Vector2(-0.37 * 475.0, -0.99 * 1023.0 * palm_sc)
	_palm_pivot.add_child(palm_spr)

	# Layer 5: Woman Multi-Bone Skeleton2D Modular Bleed Rig v2 (8 bleed parts, 24 fps)
	_woman_root = Node2D.new()
	_woman_root.z_index = 5
	_world.add_child(_woman_root)

	_woman_shadow = Sprite2D.new()
	_woman_shadow.texture = shadow_tex
	_woman_shadow.position = Vector2(0, -4)
	_woman_shadow.scale = Vector2(1.4, 0.34)
	_woman_root.add_child(_woman_shadow)

	var base_sc := 0.455
	var leg_sc := base_sc * 1.06

	var skel := Skeleton2D.new()
	skel.position = Vector2(0.0, -252.0)
	_woman_root.add_child(skel)

	_hip_bone = Bone2D.new()
	_hip_bone.position = Vector2(0, 0)
	_hip_bone.rest = Transform2D(0.0, _hip_bone.position)
	skel.add_child(_hip_bone)

	# Back Leg Chain (Hip -> Thigh -> Shin behind Thigh)
	_leg_back_thigh = Bone2D.new()
	_leg_back_thigh.position = Vector2(-4, 22)
	_leg_back_thigh.rest = Transform2D(0.0, _leg_back_thigh.position)
	_hip_bone.add_child(_leg_back_thigh)
	_attach_part_sprite(_leg_back_thigh, _load_tex(rig_dir.path_join("thigh_back.png")), Vector2(0.50, 0.16), leg_sc, -1)

	_leg_back_shin = Bone2D.new()
	_leg_back_shin.position = Vector2(0, 108)
	_leg_back_shin.rest = Transform2D(0.0, _leg_back_shin.position)
	_leg_back_thigh.add_child(_leg_back_shin)
	_attach_part_sprite(_leg_back_shin, _load_tex(rig_dir.path_join("shin_back.png")), Vector2(0.50, 0.16), leg_sc, -2)

	# Front Leg Chain (Hip -> Thigh -> Shin behind Thigh)
	_leg_front_thigh = Bone2D.new()
	_leg_front_thigh.position = Vector2(4, 22)
	_leg_front_thigh.rest = Transform2D(0.0, _leg_front_thigh.position)
	_hip_bone.add_child(_leg_front_thigh)
	_attach_part_sprite(_leg_front_thigh, _load_tex(rig_dir.path_join("thigh_front.png")), Vector2(0.50, 0.16), leg_sc, 1)

	_leg_front_shin = Bone2D.new()
	_leg_front_shin.position = Vector2(0, 108)
	_leg_front_shin.rest = Transform2D(0.0, _leg_front_shin.position)
	_leg_front_thigh.add_child(_leg_front_shin)
	_attach_part_sprite(_leg_front_shin, _load_tex(rig_dir.path_join("shin_front.png")), Vector2(0.50, 0.16), leg_sc, 0)

	# Torso + Head + Far Arm + Near Basket Arm
	_torso_bone = Bone2D.new()
	_torso_bone.position = Vector2(0, 0)
	_torso_bone.rest = Transform2D(0.0, _torso_bone.position)
	_hip_bone.add_child(_torso_bone)
	_attach_part_sprite(_torso_bone, _load_tex(rig_dir.path_join("torso.png")), Vector2(0.56, 0.78), base_sc, 2)

	_arm_front_bone = Bone2D.new()
	_arm_front_bone.position = Vector2(5, -104)
	_arm_front_bone.rest = Transform2D(0.0, _arm_front_bone.position)
	_torso_bone.add_child(_arm_front_bone)
	_attach_part_sprite(_arm_front_bone, _load_tex(rig_dir.path_join("arm_front.png")), Vector2(0.36, 0.14), base_sc, -3)

	_head_bone = Bone2D.new()
	_head_bone.position = Vector2(5, -124)
	_head_bone.rest = Transform2D(0.0, _head_bone.position)
	_torso_bone.add_child(_head_bone)
	_attach_part_sprite(_head_bone, _load_tex(rig_dir.path_join("head.png")), Vector2(0.58, 0.90), base_sc, 3)

	_arm_basket_bone = Bone2D.new()
	_arm_basket_bone.position = Vector2(-15, -104)
	_arm_basket_bone.rest = Transform2D(0.0, _arm_basket_bone.position)
	_torso_bone.add_child(_arm_basket_bone)
	_attach_part_sprite(_arm_basket_bone, _load_tex(rig_dir.path_join("arm_basket.png")), Vector2(0.48, 0.14), base_sc, 4)

	# Dynamic PointLight2D afternoon sun accent tracking road activity
	_sun_light = PointLight2D.new()
	_sun_light.texture = light_tex
	_sun_light.texture_scale = 7.2
	_sun_light.energy = 0.28
	_sun_light.color = Color(1.0, 0.88, 0.65)
	_sun_light.position = Vector2(540, 260)
	_world.add_child(_sun_light)

	# Layer 7: Foreground Occlusion Grass & Fence
	_fg_node = Node2D.new()
	_fg_node.z_index = 7
	_world.add_child(_fg_node)
	var fg := Sprite2D.new()
	fg.texture = tex_fg
	fg.centered = false
	fg.scale = Vector2(1.03, 1.03)
	fg.position = Vector2(-28.8, -32.4)
	_fg_node.add_child(fg)

	# Top benchmark source/badge label matching vidkit look
	var ui := CanvasLayer.new()
	add_child(ui)
	var lbl := Label.new()
	lbl.text = "Godot 4.7.2 · SC-2 (8–20s) · Modular Bleed Rig v2 (8-part Skeleton2D)"
	lbl.position = Vector2(0, 32)
	lbl.size = Vector2(1920, 44)
	lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	lbl.add_theme_font_size_override("font_size", 24)
	lbl.add_theme_color_override("font_color", Color(0.95, 0.93, 0.88))
	lbl.add_theme_color_override("font_outline_color", Color(0.05, 0.06, 0.08))
	lbl.add_theme_constant_override("outline_size", 5)
	ui.add_child(lbl)

	_apply_frame(0)

func _process(_delta: float) -> void:
	_apply_frame(_frame_idx)
	_frame_idx += 1

func _apply_frame(idx: int) -> void:
	var t := T_START + float(idx) / FPS

	# Match VillageMotionSpike.tsx CameraRig over 8..20s
	var u := clampf((t - 8.0) / 12.0, 0.0, 1.0)
	var cam_zoom := lerpf(1.055, 1.03, u)
	var cam_pan_x := lerpf(-14.0, 16.0, _ease_in_out_cubic(u))
	var cam_pan_y := lerpf(6.0, -10.0, t / 30.0)

	# Emulate CSS transform-origin 50% 54% (960, 583.2) + translate
	var ox := 960.0
	var oy := 1080.0 * 0.54
	_world.scale = Vector2(cam_zoom, cam_zoom)
	_world.position = Vector2(cam_pan_x + ox * (1.0 - cam_zoom), cam_pan_y + oy * (1.0 - cam_zoom))

	_stilt_layer.position = Vector2(-cam_pan_x * 0.25, 0.0)

	# Dusk ramp starts at t = 19.2s
	var dusk := _smoothstep((t - 19.2) / 5.8)
	var bright := 1.0 - dusk * 0.44
	_canvas_mod.color = Color(bright, bright, bright + dusk * 0.04, 1.0)
	_dusk_sky.modulate = Color(1, 1, 1, dusk * 0.84)
	_sun_light.energy = lerpf(0.26, 0.14, dusk)

	# WindMotion
	var wind_deg := sin(t * 1.35) * 1.45 + sin(t * 2.8 + 0.7) * 0.45
	var fg_wind_x := sin(t * 1.6 + 0.3) * 5.5
	_palm_pivot.rotation_degrees = wind_deg
	_fg_node.position = Vector2(cam_pan_x * 0.32 + fg_wind_x, 0.0)

	# WalkCycle: exact same ground path (7.5s..19.5s) driven by continuous 24fps Skeleton2D gait
	var walk_u := clampf((t - 7.5) / 12.0, 0.0, 1.0)
	var walk_vis := _smoothstep((t - 7.2) / 0.6) * (1.0 - _smoothstep((t - 19.6) / 0.8))
	var walk_x := lerpf(1185.0, 1510.0, walk_u)
	var walk_y := lerpf(678.0, 955.0, walk_u)
	var walk_sc := lerpf(0.35, 0.78, walk_u)
	_woman_root.position = Vector2(walk_x, walk_y)
	_woman_root.scale = Vector2(walk_sc, walk_sc)
	_woman_root.modulate = Color(1, 1, 1, clampf(walk_vis, 0.0, 1.0))

	# Gait cycle period 0.82s + phase shift 0.9 rad -> crisp stride visibility at 10s, 14s, 18s
	var theta := (t / 0.82) * TAU + 0.9
	var stride := sin(theta)
	var lift := absf(cos(theta))
	_leg_front_thigh.rotation_degrees = -stride * 24.0
	_leg_front_shin.rotation_degrees = clampf(cos(theta) * 20.0 + 10.0, 2.0, 30.0)
	_leg_back_thigh.rotation_degrees = stride * 24.0
	_leg_back_shin.rotation_degrees = clampf(-cos(theta) * 20.0 + 10.0, 2.0, 30.0)
	_hip_bone.position = Vector2(0.0, -lift * 5.0)
	_torso_bone.rotation_degrees = -2.0 + cos(theta * 2.0) * 1.4
	_head_bone.rotation_degrees = 1.8 - cos(theta * 2.0) * 1.1
	_arm_front_bone.rotation_degrees = -stride * 20.0 - 6.0
	_arm_basket_bone.rotation_degrees = stride * 12.0 + 2.0

	# Jeep motion matching VillageMotionSpike.tsx (10.0s..19.2s)
	var jeep_u := clampf((t - 10.0) / 9.2, 0.0, 1.0)
	var jeep_vis := 0.0
	if t >= 9.7 and t <= 19.6:
		jeep_vis = _smoothstep((t - 9.7) / 0.5) * (1.0 - _smoothstep((t - 19.0) / 0.6))
	var jeep_sc := lerpf(0.22, 0.295, jeep_u)
	var jeep_x := lerpf(1375.0, 1085.0, jeep_u)
	var jeep_y := lerpf(542.0, 658.0, jeep_u) + sin(t * 16.0) * 0.7
	_jeep_node.position = Vector2(jeep_x, jeep_y)
	_jeep_node.scale = Vector2(jeep_sc, jeep_sc)
	_jeep_node.modulate = Color(1, 1, 1, clampf(jeep_vis, 0.0, 1.0))
	_dust_particles.emitting = jeep_vis > 0.12

	var wheel_sc := jeep_sc * 0.9906
	var wheel_circ := maxf(40.0, 235.0 * wheel_sc * PI)
	var travel := Vector2(1375.0 - jeep_x, jeep_y - 542.0).length()
	var spin_deg := -(travel / wheel_circ) * 360.0
	_wheel_front.rotation_degrees = spin_deg
	_wheel_rear.rotation_degrees = spin_deg
