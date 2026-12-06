"""
3D Character Builder & Renderer: DAMIAN (Seri 1 — Nothing Makes Sense)
Matches the 4 approved 2D Design Sheets:
  - 'amnesia_rs'     : Hospital gown (E1-E2), bloodstains, barefoot, torn wristband + broken handcuff (right wrist)
  - 'amnesia_hoodie' : Worn blood-stained charcoal hoodie, kangaroo pocket, cargo pants, boots, torn wristband
  - 'bos_clean'      : Tailored charcoal mafia suit, white shirt, crimson tie, slicked-back hair, clean face
  - 'bos_wounded'    : Torn blood-stained suit, loosened tie, split lip, temple scar, cheek bruise

Proportions: Tall adult ~1:7.8 (~1.86m tall, head ~0.238m), natural asymmetrical contrapposto poses,
soft 3-tone cel-shading + crisp dark ink outline.
"""
import bpy
import bmesh
import math
import os
import sys
from mathutils import Vector, Matrix, Euler


def hexc(h, a=1.0):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (a,)


class MatLib:
    def __init__(self):
        self.mats = {}
        self.ink = self._make_ink('#120e12')

    def _make_ink(self, col):
        m = bpy.data.materials.new('ink_outline')
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        o = nt.nodes.new('ShaderNodeOutputMaterial')
        e = nt.nodes.new('ShaderNodeEmission')
        e.inputs[0].default_value = hexc(col)
        e.inputs[1].default_value = 1.0
        t = nt.nodes.new('ShaderNodeBsdfTransparent')
        g = nt.nodes.new('ShaderNodeNewGeometry')
        mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(g.outputs['Backfacing'], mx.inputs[0])
        nt.links.new(e.outputs[0], mx.inputs[1])
        nt.links.new(t.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], o.inputs[0])
        try:
            m.surface_render_method = 'DITHERED'
        except Exception:
            pass
        m.use_backface_culling = False
        try:
            m.use_backface_culling_shadow = True
        except Exception:
            pass
        return m

    def cel(self, name, col, shadow_tint=(0.60, 0.56, 0.66), hi_mul=1.10,
            noise_amp=0.0, spec=0.10, unlit=False):
        """Soft cel-shading with optional subtle procedural cloth/skin micro-variation."""
        key = (name, col, shadow_tint, hi_mul, noise_amp, spec, unlit)
        if key in self.mats:
            return self.mats[key]
        m = bpy.data.materials.new('m_' + name)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        o = nt.nodes.new('ShaderNodeOutputMaterial')
        base = hexc(col)

        if unlit:
            e = nt.nodes.new('ShaderNodeEmission')
            e.inputs[0].default_value = base
            e.inputs[1].default_value = 1.0
            nt.links.new(e.outputs[0], o.inputs[0])
        else:
            bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
            bsdf.inputs['Base Color'].default_value = (1, 1, 1, 1)
            bsdf.inputs['Roughness'].default_value = 0.70
            try:
                bsdf.inputs['Specular IOR Level'].default_value = spec
            except Exception:
                pass

            s2rgb = nt.nodes.new('ShaderNodeShaderToRGB')
            ramp = nt.nodes.new('ShaderNodeValToRGB')
            ramp.color_ramp.interpolation = 'LINEAR'
            e0 = ramp.color_ramp.elements[0]
            e0.position = 0.20
            e0.color = (base[0] * shadow_tint[0], base[1] * shadow_tint[1], base[2] * shadow_tint[2], 1.0)
            e1 = ramp.color_ramp.elements[1]
            e1.position = 0.36
            e1.color = base
            e2 = ramp.color_ramp.elements.new(0.84)
            e2.color = (min(1.0, base[0] * hi_mul), min(1.0, base[1] * hi_mul), min(1.0, base[2] * hi_mul), 1.0)

            nt.links.new(bsdf.outputs['BSDF'], s2rgb.inputs['Shader'])
            nt.links.new(s2rgb.outputs['Color'], ramp.inputs['Fac'])

            em = nt.nodes.new('ShaderNodeEmission')
            em.inputs[1].default_value = 1.0

            if noise_amp > 0.0:
                tc = nt.nodes.new('ShaderNodeTexCoord')
                ns = nt.nodes.new('ShaderNodeTexNoise')
                ns.inputs['Scale'].default_value = 18.0
                ns.inputs['Detail'].default_value = 4.0
                nr = nt.nodes.new('ShaderNodeValToRGB')
                nr.color_ramp.elements[0].position = 0.35
                nr.color_ramp.elements[0].color = (1.0 - noise_amp, 1.0 - noise_amp, 1.0 - noise_amp, 1.0)
                nr.color_ramp.elements[1].position = 0.70
                nr.color_ramp.elements[1].color = (1.0 + noise_amp * 0.5, 1.0 + noise_amp * 0.5, 1.0 + noise_amp * 0.5, 1.0)
                mult = nt.nodes.new('ShaderNodeMix')
                mult.data_type = 'RGBA'
                mult.blend_type = 'MULTIPLY'
                mult.inputs['Factor'].default_value = 1.0
                nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
                nt.links.new(ns.outputs['Fac'], nr.inputs['Fac'])
                nt.links.new(ramp.outputs['Color'], mult.inputs[6])
                nt.links.new(nr.outputs['Color'], mult.inputs[7])
                nt.links.new(mult.outputs[2], em.inputs[0])
            else:
                nt.links.new(ramp.outputs['Color'], em.inputs[0])

            nt.links.new(em.outputs[0], o.inputs[0])

        self.mats[key] = m
        return m


def make_obj(name, bm, mat, loc=(0, 0, 0), rot=(0, 0, 0), parent=None,
             ink_mat=None, ink_thick=0.0042, subdiv=1, smooth=True, shadow=True):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(mat)
    o.location = loc
    o.rotation_euler = rot
    o.visible_shadow = shadow
    if parent is not None:
        o.parent = parent
    if subdiv > 0:
        sd = o.modifiers.new('subdiv', 'SUBSURF')
        sd.levels = subdiv
        sd.render_levels = subdiv
    if ink_mat is not None and ink_thick > 0:
        o.data.materials.append(ink_mat)
        s = o.modifiers.new('ink', 'SOLIDIFY')
        s.thickness = ink_thick
        s.offset = 1.0
        s.use_flip_normals = True
        s.material_offset = 1
        s.use_rim = False
    return o


def loft_rings(rings_spec, seg=22, cap_start=True, cap_end=True, wrinkle=0.0):
    """Loft continuous organic/cloth rings with optional subtle cloth fold ripples."""
    bm = bmesh.new()
    rings = []
    for r_i, (c, rx, ry, rx_ang) in enumerate(rings_spec):
        cx, cy, cz = c
        rot_m = Matrix.Rotation(rx_ang, 3, 'X')
        ring = []
        for i in range(seg):
            a = (i / seg) * 2.0 * math.pi
            fold = 1.0 + wrinkle * math.sin(a * 5.0 + r_i * 1.4) * math.cos(r_i * 0.9)
            p = Vector((math.cos(a) * rx * fold, math.sin(a) * ry * fold, 0.0))
            p = rot_m @ p + Vector((cx, cy, cz))
            ring.append(bm.verts.new(p))
        rings.append(ring)

    for r_idx in range(len(rings) - 1):
        A, B = rings[r_idx], rings[r_idx + 1]
        for i in range(seg):
            ni = (i + 1) % seg
            bm.faces.new([A[i], A[ni], B[ni], B[i]])

    if cap_start:
        bm.faces.new(list(reversed(rings[0])))
    if cap_end:
        bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def make_strand(pts_radii, seg=8):
    bm = bmesh.new()
    rings = []
    for i, (p, rx, rz) in enumerate(pts_radii):
        p = Vector(p)
        if i == 0:
            d = (Vector(pts_radii[1][0]) - p).normalized()
        elif i == len(pts_radii) - 1:
            d = (p - Vector(pts_radii[i - 1][0])).normalized()
        else:
            d = (Vector(pts_radii[i + 1][0]) - Vector(pts_radii[i - 1][0])).normalized()
        up = Vector((0, 0, 1)) if abs(d.z) < 0.9 else Vector((1, 0, 0))
        side = d.cross(up).normalized()
        norm = side.cross(d).normalized()
        ring = []
        for j in range(seg):
            a = (j / seg) * 2.0 * math.pi
            off = side * (math.cos(a) * rx) + norm * (math.sin(a) * rz)
            ring.append(bm.verts.new(p + off))
        rings.append(ring)
    for i in range(len(rings) - 1):
        A, B = rings[i], rings[i + 1]
        for j in range(seg):
            nj = (j + 1) % seg
            bm.faces.new([A[j], A[nj], B[nj], B[j]])
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def build_sculpted_head(hz=1.735):
    """
    Tall 1:7.8 adult head (~0.238m tall, z: 1.62 -> 1.855) with strong jawline,
    cheekbones, brow ridge, eye sockets, sculpted nose, and lip shelf.
    """
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=4, radius=0.104)

    for v in bm.verts:
        x, y, z = v.co.x, v.co.y, v.co.z
        x *= 0.86
        y *= 0.98
        z *= 1.15

        if z < 0.0:
            t = min(1.0, abs(z) / 0.12)
            x *= (1.0 - 0.36 * (t ** 1.25))
            if y < 0:
                y *= (1.0 - 0.10 * t)
                if abs(x) < 0.040 and z < -0.065:
                    y -= 0.012 * (1.0 - abs(x) / 0.040)
            else:
                y *= (1.0 - 0.24 * t)

        if abs(x) > 0.068 and z > -0.02:
            x *= 0.93

        if y < -0.035:
            for ex in (-0.032, 0.032):
                dx = (x - ex) / 0.022
                dz = (z - 0.012) / 0.016
                d2 = dx * dx + dz * dz
                if d2 < 1.0:
                    y += (1.0 - d2) * 0.015

            bx_dist = min(1.0, abs(x) / 0.062)
            bz_dist = abs(z - 0.034) / 0.014
            if bz_dist < 1.0 and bx_dist < 1.0:
                y -= (1.0 - bz_dist) * (1.0 - bx_dist * 0.55) * 0.010

            for cx_s in (-0.046, 0.046):
                cdx = (x - cx_s) / 0.024
                cdz = (z - (-0.018)) / 0.020
                cd2 = cdx * cdx + cdz * cdz
                if cd2 < 1.0:
                    y -= (1.0 - cd2) * 0.009

            if abs(x) < 0.018 and -0.030 < z < 0.024:
                nx = 1.0 - (abs(x) / 0.018) ** 1.4
                if z > -0.020:
                    nz = 1.0 - (z - (-0.020)) / 0.044
                    y -= nx * (0.007 + 0.020 * nz)
                else:
                    nz = 1.0 - ((-0.020) - z) / 0.011
                    y -= nx * 0.022 * max(0.0, nz)

            if abs(x) < 0.028 and -0.066 < z < -0.040:
                mx = 1.0 - (abs(x) / 0.028) ** 1.5
                mz = 1.0 - abs(z - (-0.052)) / 0.013
                if mz > 0:
                    y -= mx * mz * 0.007

        v.co = Vector((x, y, z + hz))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def build_hand_mesh(sgn=1):
    """Articulated stylized hand: palm + 4 separate fingers + thumb."""
    bm = bmesh.new()
    res_p = bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(0.024, 0.056, 0.068), verts=res_p['verts'])
    bmesh.ops.bevel(bm, geom=bm.edges, offset=0.007, segments=2, affect='EDGES', clamp_overlap=True)

    # 4 distinct fingers
    for i, (fy, fl) in enumerate(((-0.020, 0.056), (-0.007, 0.064), (0.007, 0.060), (0.020, 0.048))):
        res_f = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
        for v in res_f['verts']:
            v.co.x *= 0.0065
            v.co.y *= 0.0065
            v.co.z *= (fl * 0.5)
            v.co += Vector((0.0, fy, -0.034 - fl * 0.45))

    # Thumb
    res_t = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
    for v in res_t['verts']:
        v.co.x *= 0.0085
        v.co.y *= 0.010
        v.co.z *= 0.022
        v.co += Vector((-sgn * 0.008, -0.032, -0.014))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def create_damian_rig(name, loc=(0, 0, 0), rot=(0, 0, 0)):
    arm_data = bpy.data.armatures.new(name + '_arm')
    arm = bpy.data.objects.new(name, arm_data)
    bpy.context.scene.collection.objects.link(arm)
    arm.location = loc
    arm.rotation_euler = rot

    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm_data.edit_bones

    def bone(bname, head, tail, parent_name=None, connect=False):
        b = eb.new(bname)
        b.head = head
        b.tail = tail
        if parent_name:
            b.parent = eb[parent_name]
            b.use_connect = connect
        return b

    # Tall ~1.86m (1:7.8 ratio)
    bone('pelvis', (0, 0, 0.94), (0, 0, 1.07))
    bone('spine', (0, 0, 1.07), (0, 0, 1.29), 'pelvis', True)
    bone('chest', (0, 0, 1.29), (0, 0, 1.54), 'spine', True)
    bone('neck', (0, 0, 1.54), (0, 0, 1.62), 'chest', True)
    bone('head', (0, 0, 1.62), (0, 0, 1.86), 'neck', True)

    for side, sgn in (('L', 1), ('R', -1)):
        bone(f'upper_arm_{side}', (sgn * 0.215, 0.01, 1.49), (sgn * 0.255, 0.01, 1.21), 'chest', False)
        bone(f'forearm_{side}', (sgn * 0.255, 0.01, 1.21), (sgn * 0.275, -0.015, 0.95), f'upper_arm_{side}', True)
        bone(f'hand_{side}', (sgn * 0.275, -0.015, 0.95), (sgn * 0.275, -0.015, 0.82), f'forearm_{side}', True)

        bone(f'thigh_{side}', (sgn * 0.098, 0, 0.94), (sgn * 0.098, 0, 0.51), 'pelvis', False)
        bone(f'shin_{side}', (sgn * 0.098, 0, 0.51), (sgn * 0.098, 0, 0.08), f'thigh_{side}', True)
        bone(f'foot_{side}', (sgn * 0.098, 0, 0.08), (sgn * 0.098, -0.16, 0.02), f'shin_{side}', True)

    bpy.ops.object.mode_set(mode='OBJECT')
    return arm


def bind_to_bone(obj, arm, bone_name, world_pos=(0, 0, 0), world_rot=(0, 0, 0)):
    pb = arm.pose.bones[bone_name]
    b_rot = pb.matrix.to_3x3().to_4x4()
    b_tail_mat = Matrix.Translation(pb.tail) @ b_rot
    target_mat = Matrix.Translation(world_pos) @ Euler(world_rot, 'XYZ').to_matrix().to_4x4()
    local_mat = b_tail_mat.inverted() @ target_mat
    obj.parent = arm
    obj.parent_type = 'BONE'
    obj.parent_bone = bone_name
    obj.matrix_local = local_mat


def auto_skin_to_armature(obj, arm):
    obj.parent = arm
    mod = obj.modifiers.new('Armature', 'ARMATURE')
    mod.object = arm
    mod.use_vertex_groups = True

    bones = [(b.name, Vector(b.head_local), Vector(b.tail_local)) for b in arm.data.bones]
    vgroups = {bname: obj.vertex_groups.new(name=bname) for bname, _, _ in bones}

    for v in obj.data.vertices:
        p = v.co
        dists = []
        for bname, h, t in bones:
            ab = t - h
            ab_len2 = ab.length_squared
            if ab_len2 < 1e-8:
                d = (p - h).length
            else:
                u = max(0.0, min(1.0, (p - h).dot(ab) / ab_len2))
                d = (p - (h + ab * u)).length
            if abs(p.x) < 0.15 and ('arm' in bname or 'hand' in bname):
                d += 0.35
            if abs(p.x) >= 0.15 and bname in ('spine', 'chest', 'pelvis'):
                d += 0.25
            if p.z < 0.94 and bname in ('spine', 'chest', 'pelvis'):
                d += 0.20
            dists.append((d, bname))
        dists.sort(key=lambda x: x[0])
        d0, b0 = dists[0]
        d1, b1 = dists[1]
        w0 = 1.0 / (d0 ** 3 + 1e-5)
        w1 = 1.0 / (d1 ** 3 + 1e-5)
        tot = w0 + w1
        vgroups[b0].add([v.index], w0 / tot, 'REPLACE')
        vgroups[b1].add([v.index], w1 / tot, 'REPLACE')


def build_damian(mlib, variant='amnesia_hoodie', loc=(0, 0, 0), rot=(0, 0, 0)):
    """
    variant: 'amnesia_rs' | 'amnesia_hoodie' | 'bos_clean' | 'bos_wounded'
    """
    arm = create_damian_rig(f'Damian_{variant}', loc=loc, rot=rot)
    ink = mlib.ink
    hz = 1.735  # tall head center

    # Warm skin, dark blue-grey-crimson palette
    if variant == 'bos_clean':
        m_skin = mlib.cel('skin_warm', '#ecc3a8', shadow_tint=(0.68, 0.54, 0.56), hi_mul=1.06)
    else:
        m_skin = mlib.cel('skin_worn', '#e3baa2', shadow_tint=(0.64, 0.54, 0.60), hi_mul=1.05)

    m_hair = mlib.cel('hair_black', '#16171e', shadow_tint=(0.45, 0.48, 0.60), hi_mul=1.40)
    m_sclera = mlib.cel('sclera', '#f4f3ef', unlit=True)
    m_iris = mlib.cel('iris_hazel', '#342620', shadow_tint=(0.6, 0.6, 0.6))
    m_pupil = mlib.cel('pupil', '#0a090c', unlit=True)
    m_lip = mlib.cel('lip', '#bd8676', shadow_tint=(0.68, 0.56, 0.58))
    m_blood = mlib.cel('blood', '#6e1015', shadow_tint=(0.50, 0.40, 0.42), noise_amp=0.12)
    m_scar = mlib.cel('scar', '#9b2b30', shadow_tint=(0.65, 0.55, 0.58))
    m_bruise = mlib.cel('bruise', '#684866', shadow_tint=(0.65, 0.60, 0.68))
    m_metal = mlib.cel('metal', '#8e98a6', shadow_tint=(0.48, 0.52, 0.62), hi_mul=1.35)
    m_band = mlib.cel('wristband', '#e6e8eb', shadow_tint=(0.72, 0.75, 0.80))

    # ---------------- 1. HEAD & FACE ----------------
    bind_to_bone(make_obj(f'{variant}_head', build_sculpted_head(hz), m_skin,
                          ink_mat=ink, ink_thick=0.0044, subdiv=1), arm, 'head')

    for sgn, side in ((1, 'L'), (-1, 'R')):
        bm_ear = bmesh.new()
        bmesh.ops.create_icosphere(bm_ear, subdivisions=2, radius=0.020)
        for v in bm_ear.verts:
            v.co.x *= 0.44
            v.co.y *= 0.78
            v.co.z *= 1.32
            v.co += Vector((sgn * 0.092, 0.008, hz - 0.005))
        bind_to_bone(make_obj(f'{variant}_ear_{side}', bm_ear, m_skin, ink_mat=ink, ink_thick=0.0032, subdiv=1), arm, 'head')

        ex = sgn * 0.032
        bm_sc = bmesh.new()
        bmesh.ops.create_uvsphere(bm_sc, u_segments=16, v_segments=12, radius=0.014)
        for v in bm_sc.verts:
            v.co.x *= 1.15
            v.co.y *= 0.55
            v.co.z *= 0.76
            v.co += Vector((ex, -0.084, hz + 0.012))
        bind_to_bone(make_obj(f'{variant}_sclera_{side}', bm_sc, m_sclera, ink_mat=ink, ink_thick=0.0016, subdiv=0, shadow=False), arm, 'head')

        bm_ir = bmesh.new()
        bmesh.ops.create_uvsphere(bm_ir, u_segments=14, v_segments=10, radius=0.0082)
        for v in bm_ir.verts:
            v.co.y *= 0.45
            v.co += Vector((ex, -0.089, hz + 0.012))
        bind_to_bone(make_obj(f'{variant}_iris_{side}', bm_ir, m_iris, ink_mat=None, subdiv=0, shadow=False), arm, 'head')

        bm_pu = bmesh.new()
        bmesh.ops.create_uvsphere(bm_pu, u_segments=12, v_segments=8, radius=0.0044)
        for v in bm_pu.verts:
            v.co.y *= 0.4
            v.co += Vector((ex, -0.092, hz + 0.012))
        bind_to_bone(make_obj(f'{variant}_pupil_{side}', bm_pu, m_pupil, ink_mat=None, subdiv=0, shadow=False), arm, 'head')

        bm_hi = bmesh.new()
        bmesh.ops.create_uvsphere(bm_hi, u_segments=8, v_segments=6, radius=0.0022)
        for v in bm_hi.verts:
            v.co += Vector((ex + 0.003, -0.0935, hz + 0.0155))
        bind_to_bone(make_obj(f'{variant}_eyehi_{side}', bm_hi, m_sclera, ink_mat=None, subdiv=0, shadow=False), arm, 'head')

        bm_lid = make_strand([
            ((ex - sgn * 0.017, -0.085, hz + 0.018), 0.0028, 0.0035),
            ((ex, -0.091, hz + 0.022), 0.0038, 0.0042),
            ((ex + sgn * 0.016, -0.084, hz + 0.017), 0.0028, 0.0035),
        ], seg=6)
        bind_to_bone(make_obj(f'{variant}_lid_{side}', bm_lid, m_hair, ink_mat=None, subdiv=0, shadow=False), arm, 'head')

        # Mobile expressive eyebrows
        tilt = 0.004 if variant == 'amnesia_rs' else -0.005
        bm_br = make_strand([
            ((ex - sgn * 0.018, -0.091, hz + 0.032 + tilt), 0.0034, 0.0032),
            ((ex, -0.095, hz + 0.035), 0.0042, 0.0036),
            ((ex + sgn * 0.017, -0.088, hz + 0.033 - tilt), 0.0030, 0.0028),
        ], seg=6)
        bind_to_bone(make_obj(f'{variant}_brow_{side}', bm_br, m_hair, ink_mat=None, subdiv=1, shadow=False), arm, 'head')

    bm_mo = make_strand([
        ((-0.019, -0.087, hz - 0.052), 0.0020, 0.0022),
        ((0.0, -0.092, hz - 0.050), 0.0025, 0.0028),
        ((0.019, -0.087, hz - 0.052), 0.0020, 0.0022),
    ], seg=6)
    bind_to_bone(make_obj(f'{variant}_mouth', bm_mo, m_lip, ink_mat=ink, ink_thick=0.001, subdiv=1, shadow=False), arm, 'head')

    # ---------------- 2. HAIR (consistent across sheets) ----------------
    bm_cap = bmesh.new()
    bmesh.ops.create_icosphere(bm_cap, subdivisions=3, radius=0.107)
    for v in bm_cap.verts:
        v.co.x *= 0.90
        v.co.y *= 1.02
        v.co.z *= 1.09
        v.co += Vector((0, 0.014, hz + 0.022))
    bind_to_bone(make_obj(f'{variant}_haircap', bm_cap, m_hair, ink_mat=ink, ink_thick=0.004, subdiv=1), arm, 'head')

    if variant == 'bos_clean':
        for sx in (-0.050, -0.018, 0.018, 0.050):
            bm_st = make_strand([
                ((sx * 0.8, -0.065, hz + 0.075), 0.018, 0.011),
                ((sx, 0.0, hz + 0.115), 0.024, 0.014),
                ((sx * 1.1, 0.078, hz + 0.082), 0.020, 0.013),
                ((sx * 1.1, 0.108, hz + 0.012), 0.010, 0.008),
            ], seg=8)
            bind_to_bone(make_obj(f'{variant}_slick_{sx}', bm_st, m_hair, ink_mat=ink, ink_thick=0.0028, subdiv=1), arm, 'head')
    else:
        # Short-to-medium tapered tousled locks (matches RS, Hoodie, Wounded Suit sheets)
        bangs = [
            [((-0.01, 0.01, hz + 0.112), 0.022, 0.014), ((-0.040, -0.062, hz + 0.095), 0.019, 0.012), ((-0.062, -0.095, hz + 0.048), 0.009, 0.007), ((-0.068, -0.098, hz + 0.026), 0.002, 0.002)],
            [((-0.005, 0.01, hz + 0.115), 0.024, 0.014), ((-0.010, -0.068, hz + 0.098), 0.020, 0.012), ((-0.016, -0.102, hz + 0.050), 0.010, 0.007), ((-0.020, -0.105, hz + 0.028), 0.002, 0.002)],
            [((0.01, 0.01, hz + 0.112), 0.022, 0.014), ((0.030, -0.066, hz + 0.096), 0.019, 0.012), ((0.045, -0.098, hz + 0.052), 0.009, 0.007), ((0.050, -0.102, hz + 0.032), 0.002, 0.002)],
            [((0.028, 0.01, hz + 0.105), 0.021, 0.013), ((0.066, -0.048, hz + 0.088), 0.018, 0.012), ((0.088, -0.072, hz + 0.042), 0.009, 0.007), ((0.092, -0.074, hz + 0.018), 0.002, 0.002)],
            [((-0.028, 0.01, hz + 0.105), 0.021, 0.013), ((-0.068, -0.045, hz + 0.085), 0.018, 0.012), ((-0.088, -0.068, hz + 0.040), 0.009, 0.007), ((-0.094, -0.070, hz + 0.016), 0.002, 0.002)],
        ]
        for idx, bpts in enumerate(bangs):
            bind_to_bone(make_obj(f'{variant}_bang_{idx}', make_strand(bpts, 8), m_hair,
                                  ink_mat=ink, ink_thick=0.0028, subdiv=1), arm, 'head')

    # ---------------- 3. WOUNDS & SCARS ----------------
    if variant != 'bos_clean':
        # Temple scar + dried blood on right temple (viewer's left)
        bm_sc = make_strand([
            ((-0.058, -0.082, hz + 0.050), 0.0032, 0.0022),
            ((-0.065, -0.076, hz + 0.040), 0.0036, 0.0025),
            ((-0.072, -0.070, hz + 0.028), 0.0022, 0.0018),
        ], seg=6)
        bind_to_bone(make_obj(f'{variant}_scar', bm_sc, m_scar, ink_mat=None, subdiv=1, shadow=False), arm, 'head')

        bm_bl = make_strand([
            ((-0.065, -0.078, hz + 0.040), 0.0022, 0.0018),
            ((-0.068, -0.078, hz + 0.020), 0.0020, 0.0018),
            ((-0.069, -0.077, hz + 0.005), 0.0010, 0.0012),
        ], seg=6)
        bind_to_bone(make_obj(f'{variant}_blood_f', bm_bl, m_blood, ink_mat=None, subdiv=1, shadow=False), arm, 'head')

        bm_br = bmesh.new()
        bmesh.ops.create_icosphere(bm_br, subdivisions=2, radius=0.016)
        for v in bm_br.verts:
            v.co.x *= 1.15
            v.co.y *= 0.25
            v.co.z *= 0.72
            v.co += Vector((0.054, -0.078, hz - 0.016))
        bind_to_bone(make_obj(f'{variant}_bruise', bm_br, m_bruise, ink_mat=None, subdiv=0, shadow=False), arm, 'head')

        if variant == 'bos_wounded':
            # Split lip blood
            bm_sl = make_strand([
                ((0.006, -0.091, hz - 0.052), 0.0020, 0.0018),
                ((0.007, -0.090, hz - 0.066), 0.0014, 0.0014),
            ], seg=6)
            bind_to_bone(make_obj(f'{variant}_splitlip', bm_sl, m_blood, ink_mat=None, subdiv=1, shadow=False), arm, 'head')

    # ---------------- 4. NECK + BODY + CLOTHING ----------------
    neck_bm = loft_rings([((0, 0.008, 1.52), 0.048, 0.048, 0), ((0, 0.006, 1.60), 0.041, 0.043, 0), ((0, 0.002, 1.66), 0.042, 0.043, 0)], 16)
    auto_skin_to_armature(make_obj(f'{variant}_neck', neck_bm, m_skin, ink_mat=ink, ink_thick=0.0038, subdiv=1), arm)

    if variant == 'amnesia_rs':
        m_gown = mlib.cel('rs_gown', '#bdd0da', shadow_tint=(0.64, 0.68, 0.78), noise_amp=0.06)
        gown_rings = [
            ((0, 0.0, 0.78), 0.195, 0.130, 0),
            ((0, 0.0, 0.96), 0.168, 0.118, 0),
            ((0, 0.0, 1.14), 0.156, 0.110, 0),
            ((0, 0.0, 1.32), 0.178, 0.120, 0),
            ((0, 0.0, 1.48), 0.210, 0.120, 0),
            ((0, 0.005, 1.54), 0.132, 0.088, 0),
        ]
        auto_skin_to_armature(make_obj(f'{variant}_gown', loft_rings(gown_rings, 24, wrinkle=0.035), m_gown, ink_mat=ink, ink_thick=0.0046, subdiv=1), arm)

        for sgn, side in ((1, 'L'), (-1, 'R')):
            leg_rings = [
                ((sgn * 0.098, 0, 0.06), 0.046, 0.046, 0),
                ((sgn * 0.098, 0, 0.18), 0.050, 0.052, 0),
                ((sgn * 0.098, 0, 0.34), 0.058, 0.060, 0),
                ((sgn * 0.098, 0, 0.52), 0.062, 0.064, 0),
                ((sgn * 0.098, 0, 0.74), 0.078, 0.080, 0),
                ((sgn * 0.098, 0, 0.95), 0.088, 0.090, 0),
            ]
            auto_skin_to_armature(make_obj(f'{variant}_leg_{side}', loft_rings(leg_rings, 18, wrinkle=0.025), m_gown, ink_mat=ink, ink_thick=0.0042, subdiv=1), arm)

            bm_ft = bmesh.new()
            res_ft = bmesh.ops.create_cube(bm_ft, size=1.0)
            bmesh.ops.scale(bm_ft, vec=(0.082, 0.22, 0.058), verts=res_ft['verts'])
            bmesh.ops.bevel(bm_ft, geom=bm_ft.edges, offset=0.018, segments=2, affect='EDGES', clamp_overlap=True)
            for v in bm_ft.verts:
                v.co += Vector((sgn * 0.098, -0.058, 0.030))
            bind_to_bone(make_obj(f'{variant}_foot_{side}', bm_ft, m_skin, ink_mat=ink, ink_thick=0.0038, subdiv=1), arm, f'foot_{side}')

            slv_rings = [((sgn * 0.192, 0.01, 1.49), 0.060, 0.060, 0), ((sgn * 0.228, 0.01, 1.35), 0.054, 0.054, 0)]
            auto_skin_to_armature(make_obj(f'{variant}_slv_{side}', loft_rings(slv_rings, 16, wrinkle=0.03), m_gown, ink_mat=ink, ink_thick=0.004, subdiv=1), arm)
            bare_rings = [
                ((sgn * 0.225, 0.01, 1.37), 0.044, 0.044, 0),
                ((sgn * 0.255, 0.01, 1.21), 0.038, 0.038, 0),
                ((sgn * 0.268, 0.0, 1.07), 0.035, 0.035, 0),
                ((sgn * 0.275, -0.015, 0.94), 0.027, 0.027, 0),
            ]
            auto_skin_to_armature(make_obj(f'{variant}_arm_{side}', loft_rings(bare_rings, 16), m_skin, ink_mat=ink, ink_thick=0.0038, subdiv=1), arm)

        # Bloodstains on gown
        for idx, (bx, by, bz, rx, rz) in enumerate((
            (-0.058, -0.118, 1.36, 0.045, 0.058),
            (-0.038, -0.114, 1.28, 0.028, 0.040),
            (0.062, -0.112, 1.08, 0.035, 0.045),
        )):
            bm_b = bmesh.new()
            bmesh.ops.create_icosphere(bm_b, subdivisions=2, radius=1.0)
            for v in bm_b.verts:
                v.co.x *= rx
                v.co.y *= 0.012
                v.co.z *= rz
                v.co += Vector((bx, by, bz))
            auto_skin_to_armature(make_obj(f'{variant}_gblood_{idx}', bm_b, m_blood, ink_mat=None, subdiv=0, shadow=False), arm)

        # Torn wristband + broken steel handcuff consistently on RIGHT wrist (-X)
        bm_wb = bmesh.new()
        bmesh.ops.create_cone(bm_wb, cap_ends=True, cap_tris=False, segments=16, radius1=0.032, radius2=0.032, depth=0.022)
        for v in bm_wb.verts:
            v.co += Vector((-0.274, -0.015, 0.965))
        auto_skin_to_armature(make_obj(f'{variant}_wband', bm_wb, m_band, ink_mat=ink, ink_thick=0.0025, subdiv=0), arm)

        bm_hc = bmesh.new()
        bmesh.ops.create_cone(bm_hc, cap_ends=True, cap_tris=False, segments=18, radius1=0.036, radius2=0.036, depth=0.018)
        for v in bm_hc.verts:
            v.co += Vector((-0.275, -0.015, 0.942))
        auto_skin_to_armature(make_obj(f'{variant}_cuff', bm_hc, m_metal, ink_mat=ink, ink_thick=0.003, subdiv=0), arm)
        for ci, cz in enumerate((0.918, 0.896, 0.874)):
            bm_lk = bmesh.new()
            bmesh.ops.create_cube(bm_lk, size=1.0)
            bmesh.ops.scale(bm_lk, vec=(0.012, 0.018, 0.026), verts=bm_lk.verts)
            for v in bm_lk.verts:
                v.co += Vector((-0.295, -0.015, cz))
            auto_skin_to_armature(make_obj(f'{variant}_cufflk_{ci}', bm_lk, m_metal, ink_mat=ink, ink_thick=0.002, subdiv=0), arm)

    elif variant == 'amnesia_hoodie':
        m_hoodie = mlib.cel('hoodie_charcoal', '#34383f', shadow_tint=(0.48, 0.52, 0.62), noise_amp=0.08)
        m_tee = mlib.cel('tee_dark', '#181a20', shadow_tint=(0.45, 0.45, 0.55))
        m_cargo = mlib.cel('cargo_navy', '#242934', shadow_tint=(0.48, 0.52, 0.62), noise_amp=0.07)
        m_boot = mlib.cel('boot_worn', '#1c1816', shadow_tint=(0.45, 0.45, 0.52))

        torso_rings = [
            ((0, 0.0, 0.90), 0.172, 0.122, 0),
            ((0, 0.0, 1.02), 0.160, 0.114, 0),
            ((0, 0.0, 1.16), 0.156, 0.110, 0),
            ((0, 0.0, 1.33), 0.184, 0.124, 0),
            ((0, 0.0, 1.49), 0.218, 0.124, 0),
            ((0, 0.006, 1.55), 0.132, 0.092, 0),
        ]
        auto_skin_to_armature(make_obj(f'{variant}_torso', loft_rings(torso_rings, 24, wrinkle=0.03), m_hoodie, ink_mat=ink, ink_thick=0.0048, subdiv=1), arm)

        # Hood draped around neck/back
        hood_rings = [((0, 0.035, 1.50), 0.142, 0.096, 0.22), ((0, 0.048, 1.57), 0.132, 0.088, 0.28)]
        auto_skin_to_armature(make_obj(f'{variant}_hood', loft_rings(hood_rings, 18, wrinkle=0.04), m_hoodie, ink_mat=ink, ink_thick=0.004, subdiv=1), arm)

        # Kangaroo pocket
        bm_pk = bmesh.new()
        res_pk = bmesh.ops.create_cube(bm_pk, size=1.0)
        bmesh.ops.scale(bm_pk, vec=(0.20, 0.035, 0.13), verts=res_pk['verts'])
        bmesh.ops.bevel(bm_pk, geom=bm_pk.edges, offset=0.012, segments=2, affect='EDGES', clamp_overlap=True)
        for v in bm_pk.verts:
            v.co += Vector((0, -0.108, 1.03))
        auto_skin_to_armature(make_obj(f'{variant}_pocket', bm_pk, m_hoodie, ink_mat=ink, ink_thick=0.003, subdiv=1), arm)

        # Bloodstains on hoodie
        for idx, (bx, by, bz, rx, rz) in enumerate((
            (-0.070, -0.122, 1.38, 0.036, 0.046),
            (0.045, -0.118, 1.05, 0.032, 0.036),
        )):
            bm_b = bmesh.new()
            bmesh.ops.create_icosphere(bm_b, subdivisions=2, radius=1.0)
            for v in bm_b.verts:
                v.co.x *= rx
                v.co.y *= 0.012
                v.co.z *= rz
                v.co += Vector((bx, by, bz))
            auto_skin_to_armature(make_obj(f'{variant}_hblood_{idx}', bm_b, m_blood, ink_mat=None, subdiv=0, shadow=False), arm)

        # Torn hospital wristband on left wrist (+X)
        bm_wb = bmesh.new()
        bmesh.ops.create_cone(bm_wb, cap_ends=True, cap_tris=False, segments=16, radius1=0.032, radius2=0.032, depth=0.020)
        for v in bm_wb.verts:
            v.co += Vector((0.274, -0.015, 0.945))
        auto_skin_to_armature(make_obj(f'{variant}_wband', bm_wb, m_band, ink_mat=ink, ink_thick=0.0025, subdiv=0), arm)

        for sgn, side in ((1, 'L'), (-1, 'R')):
            arm_rings = [
                ((sgn * 0.195, 0.01, 1.49), 0.064, 0.064, 0),
                ((sgn * 0.235, 0.01, 1.35), 0.056, 0.056, 0),
                ((sgn * 0.255, 0.01, 1.21), 0.050, 0.050, 0),
                ((sgn * 0.268, 0.0, 1.07), 0.046, 0.046, 0),
                ((sgn * 0.275, -0.015, 0.94), 0.038, 0.038, 0),
            ]
            auto_skin_to_armature(make_obj(f'{variant}_arm_{side}', loft_rings(arm_rings, 16, wrinkle=0.03), m_hoodie, ink_mat=ink, ink_thick=0.0044, subdiv=1), arm)

            leg_rings = [
                ((sgn * 0.098, 0, 0.08), 0.052, 0.052, 0),
                ((sgn * 0.098, 0, 0.20), 0.054, 0.056, 0),
                ((sgn * 0.098, 0, 0.36), 0.062, 0.064, 0),
                ((sgn * 0.098, 0, 0.54), 0.066, 0.068, 0),
                ((sgn * 0.098, 0, 0.75), 0.082, 0.084, 0),
                ((sgn * 0.098, 0, 0.96), 0.092, 0.094, 0),
            ]
            auto_skin_to_armature(make_obj(f'{variant}_leg_{side}', loft_rings(leg_rings, 18, wrinkle=0.025), m_cargo, ink_mat=ink, ink_thick=0.0044, subdiv=1), arm)

            # Cargo side pocket
            bm_cp = bmesh.new()
            res_cp = bmesh.ops.create_cube(bm_cp, size=1.0)
            bmesh.ops.scale(bm_cp, vec=(0.028, 0.085, 0.11), verts=res_cp['verts'])
            bmesh.ops.bevel(bm_cp, geom=bm_cp.edges, offset=0.008, segments=2, affect='EDGES', clamp_overlap=True)
            for v in bm_cp.verts:
                v.co += Vector((sgn * 0.172, 0.0, 0.62))
            auto_skin_to_armature(make_obj(f'{variant}_cpok_{side}', bm_cp, m_cargo, ink_mat=ink, ink_thick=0.003, subdiv=1), arm)

            bm_bt = bmesh.new()
            res_bt = bmesh.ops.create_cube(bm_bt, size=1.0)
            bmesh.ops.scale(bm_bt, vec=(0.092, 0.235, 0.115), verts=res_bt['verts'])
            bmesh.ops.bevel(bm_bt, geom=bm_bt.edges, offset=0.022, segments=2, affect='EDGES', clamp_overlap=True)
            for v in bm_bt.verts:
                v.co += Vector((sgn * 0.098, -0.055, 0.058))
            bind_to_bone(make_obj(f'{variant}_boot_{side}', bm_bt, m_boot, ink_mat=ink, ink_thick=0.004, subdiv=1), arm, f'foot_{side}')

    else:  # 'bos_clean' or 'bos_wounded'
        wounded = (variant == 'bos_wounded')
        m_suit = mlib.cel('suit_charcoal', '#1c1f28', shadow_tint=(0.44, 0.46, 0.58), hi_mul=1.22, noise_amp=0.04 if not wounded else 0.09)
        m_shirt = mlib.cel('shirt_white', '#efede8', shadow_tint=(0.70, 0.72, 0.80))
        m_tie = mlib.cel('tie_crimson', '#6e141c', shadow_tint=(0.52, 0.42, 0.46))
        m_shoe = mlib.cel('dress_shoe', '#101015', shadow_tint=(0.45, 0.45, 0.55), hi_mul=1.40)

        suit_rings = [
            ((0, 0.0, 0.85), 0.168, 0.114, 0),
            ((0, 0.0, 0.99), 0.152, 0.106, 0),
            ((0, 0.0, 1.15), 0.146, 0.104, 0),
            ((0, 0.0, 1.32), 0.180, 0.118, 0),
            ((0, 0.0, 1.49), 0.218, 0.120, 0),
            ((0, 0.006, 1.55), 0.126, 0.088, 0),
        ]
        auto_skin_to_armature(make_obj(f'{variant}_suit', loft_rings(suit_rings, 24, wrinkle=0.03 if wounded else 0.01),
                                       m_suit, ink_mat=ink, ink_thick=0.0048, subdiv=1), arm)

        # Visible crisp white shirt V-front
        shirt_rings = [
            ((0, -0.042, 1.24), 0.056, 0.082, 0),
            ((0, -0.044, 1.42), 0.064, 0.086, 0),
            ((0, -0.025, 1.54), 0.060, 0.078, 0),
        ]
        auto_skin_to_armature(make_obj(f'{variant}_shirt', loft_rings(shirt_rings, 16), m_shirt, ink_mat=ink, ink_thick=0.0022, subdiv=1), arm)

        # Tie (neat vs loosened)
        tie_x = 0.015 if wounded else 0.0
        bm_tie = make_strand([
            ((tie_x * 0.2, -0.108, 1.525), 0.015, 0.007),
            ((tie_x * 0.7, -0.126, 1.410), 0.013, 0.006),
            ((tie_x, -0.118, 1.270), 0.019, 0.006),
            ((tie_x * 1.1, -0.115, 1.235), 0.003, 0.004),
        ], seg=6)
        auto_skin_to_armature(make_obj(f'{variant}_tie', bm_tie, m_tie, ink_mat=ink, ink_thick=0.0018, subdiv=0), arm)

        for sgn, side in ((1, 'L'), (-1, 'R')):
            bm_lp = make_strand([
                ((sgn * 0.050, -0.095, 1.54), 0.015, 0.008),
                ((sgn * 0.065, -0.120, 1.42), 0.020, 0.008),
                ((sgn * 0.026, -0.120, 1.28), 0.012, 0.007),
            ], seg=6)
            auto_skin_to_armature(make_obj(f'{variant}_lapel_{side}', bm_lp, m_suit, ink_mat=ink, ink_thick=0.002, subdiv=0), arm)

            arm_rings = [
                ((sgn * 0.195, 0.01, 1.49), 0.062, 0.062, 0),
                ((sgn * 0.235, 0.01, 1.35), 0.054, 0.054, 0),
                ((sgn * 0.255, 0.01, 1.21), 0.048, 0.048, 0),
                ((sgn * 0.268, 0.0, 1.07), 0.044, 0.044, 0),
                ((sgn * 0.275, -0.015, 0.94), 0.035, 0.035, 0),
            ]
            auto_skin_to_armature(make_obj(f'{variant}_arm_{side}', loft_rings(arm_rings, 16, wrinkle=0.025 if wounded else 0.008),
                                           m_suit, ink_mat=ink, ink_thick=0.0044, subdiv=1), arm)

            leg_rings = [
                ((sgn * 0.098, 0, 0.07), 0.048, 0.048, 0),
                ((sgn * 0.098, 0, 0.20), 0.050, 0.052, 0),
                ((sgn * 0.098, 0, 0.36), 0.058, 0.060, 0),
                ((sgn * 0.098, 0, 0.54), 0.062, 0.064, 0),
                ((sgn * 0.098, 0, 0.75), 0.078, 0.080, 0),
                ((sgn * 0.098, 0, 0.96), 0.088, 0.090, 0),
            ]
            auto_skin_to_armature(make_obj(f'{variant}_leg_{side}', loft_rings(leg_rings, 18, wrinkle=0.02 if wounded else 0.005),
                                           m_suit, ink_mat=ink, ink_thick=0.0044, subdiv=1), arm)

            bm_sh = bmesh.new()
            res_sh = bmesh.ops.create_cube(bm_sh, size=1.0)
            bmesh.ops.scale(bm_sh, vec=(0.088, 0.24, 0.070), verts=res_sh['verts'])
            bmesh.ops.bevel(bm_sh, geom=bm_sh.edges, offset=0.018, segments=2, affect='EDGES', clamp_overlap=True)
            for v in bm_sh.verts:
                v.co += Vector((sgn * 0.098, -0.062, 0.035))
            bind_to_bone(make_obj(f'{variant}_shoe_{side}', bm_sh, m_shoe, ink_mat=ink, ink_thick=0.0038, subdiv=1), arm, f'foot_{side}')

        if wounded:
            for idx, (bx, by, bz, rx, rz) in enumerate((
                (0.055, -0.118, 1.34, 0.048, 0.062),
                (-0.045, -0.115, 1.18, 0.038, 0.045),
                (-0.098, -0.072, 0.65, 0.032, 0.050),
            )):
                bm_b = bmesh.new()
                bmesh.ops.create_icosphere(bm_b, subdivisions=2, radius=1.0)
                for v in bm_b.verts:
                    v.co.x *= rx
                    v.co.y *= 0.014
                    v.co.z *= rz
                    v.co += Vector((bx, by, bz))
                auto_skin_to_armature(make_obj(f'{variant}_wblood_{idx}', bm_b, m_blood, ink_mat=None, subdiv=0, shadow=False), arm)

    # Articulated Hands
    for sgn, side in ((1, 'L'), (-1, 'R')):
        ho = make_obj(f'{variant}_hand_{side}', build_hand_mesh(sgn), m_skin, ink_mat=ink, ink_thick=0.0032, subdiv=1)
        bind_to_bone(ho, arm, f'hand_{side}', world_pos=(sgn * 0.275, -0.015, 0.90))

    # ---------------- 5. NATURAL ASYMMETRICAL CONTRAPPOSTO POSE ----------------
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode='POSE')
    pb = arm.pose.bones

    # Weight on right leg, left leg relaxed forward/out; shoulders counter-tilted
    pb['pelvis'].rotation_euler = Euler((0.02, 0.04, -0.04))
    pb['spine'].rotation_euler = Euler((0.04, -0.03, 0.03))
    pb['chest'].rotation_euler = Euler((-0.02, -0.03, 0.04))
    pb['thigh_R'].rotation_euler = Euler((0.03, -0.03, 0.0))
    pb['shin_R'].rotation_euler = Euler((0.02, 0.0, 0.0))
    pb['thigh_L'].rotation_euler = Euler((-0.12, 0.04, 0.04))
    pb['shin_L'].rotation_euler = Euler((0.18, 0.0, 0.0))

    if variant == 'amnesia_rs':
        pb['spine'].rotation_euler = Euler((0.08, -0.03, 0.04))
        pb['head'].rotation_euler = Euler((0.04, -0.06, -0.08))
        pb['upper_arm_R'].rotation_euler = Euler((0.22, 0, -0.10))
        pb['forearm_R'].rotation_euler = Euler((0.36, 0, 0))
        pb['upper_arm_L'].rotation_euler = Euler((0.08, 0, 0.08))
        pb['forearm_L'].rotation_euler = Euler((0.16, 0, 0))
    elif variant == 'amnesia_hoodie':
        pb['head'].rotation_euler = Euler((-0.03, 0.04, 0.06))
        pb['upper_arm_R'].rotation_euler = Euler((0.12, 0, -0.08))
        pb['forearm_R'].rotation_euler = Euler((0.28, 0, 0))
        pb['upper_arm_L'].rotation_euler = Euler((0.06, 0, 0.08))
        pb['forearm_L'].rotation_euler = Euler((0.18, 0, 0))
    elif variant == 'bos_clean':
        pb['chest'].rotation_euler = Euler((-0.04, -0.02, 0.05))
        pb['head'].rotation_euler = Euler((0.02, -0.04, -0.08))
        pb['upper_arm_R'].rotation_euler = Euler((0.08, 0, -0.06))
        pb['forearm_R'].rotation_euler = Euler((0.22, 0, 0))
        pb['upper_arm_L'].rotation_euler = Euler((0.03, 0, 0.06))
        pb['forearm_L'].rotation_euler = Euler((0.12, 0, 0))
    else:  # bos_wounded
        pb['spine'].rotation_euler = Euler((0.09, -0.04, 0.05))
        pb['head'].rotation_euler = Euler((0.05, 0.05, -0.06))
        pb['upper_arm_R'].rotation_euler = Euler((0.16, 0, -0.10))
        pb['forearm_R'].rotation_euler = Euler((0.30, 0, 0))
        pb['upper_arm_L'].rotation_euler = Euler((0.08, 0, 0.12))
        pb['forearm_L'].rotation_euler = Euler((0.22, 0, 0))

    bpy.ops.object.mode_set(mode='OBJECT')
    return arm


def setup_scene_and_build(clear_existing=True):
    if clear_existing:
        for obj in list(bpy.data.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
        for me in list(bpy.data.meshes):
            bpy.data.meshes.remove(me)
        for mat in list(bpy.data.materials):
            bpy.data.materials.remove(mat)

    S = bpy.context.scene
    S.render.engine = 'BLENDER_EEVEE'
    S.render.resolution_x = 1920
    S.render.resolution_y = 1080
    S.render.image_settings.file_format = 'PNG'
    S.view_settings.view_transform = 'Standard'
    S.view_settings.look = 'None'
    S.view_settings.exposure = 0.12
    try:
        S.eevee.taa_render_samples = 32
        S.eevee.use_shadows = True
        S.eevee.use_gtao = True
    except Exception:
        pass

    if not S.world:
        S.world = bpy.data.worlds.new('StudioWorld')
    S.world.use_nodes = True
    bg = S.world.node_tree.nodes['Background']
    bg.inputs[0].default_value = hexc('#1d222c')
    bg.inputs[1].default_value = 0.60

    mlib = MatLib()

    bm_fl = bmesh.new()
    bmesh.ops.create_cube(bm_fl, size=1.0)
    bmesh.ops.scale(bm_fl, vec=(16.0, 10.0, 0.1), verts=bm_fl.verts)
    make_obj('StudioFloor', bm_fl, mlib.cel('floor', '#2a303d', shadow_tint=(0.72, 0.72, 0.80)),
             loc=(0, 0.5, -0.05), ink_mat=None, subdiv=0, smooth=False)

    ped_mat = mlib.cel('pedestal', '#3d4557', shadow_tint=(0.68, 0.70, 0.78))
    xs = (-1.80, -0.60, 0.60, 1.80)
    variants = ('amnesia_rs', 'amnesia_hoodie', 'bos_clean', 'bos_wounded')
    rots = (0.22, 0.08, -0.08, -0.22)
    for px, var, rz in zip(xs, variants, rots):
        bm_p = bmesh.new()
        bmesh.ops.create_cone(bm_p, cap_ends=True, cap_tris=False, segments=36, radius1=0.42, radius2=0.40, depth=0.04)
        make_obj(f'Ped_{var}', bm_p, ped_mat, loc=(px, 0, 0.02), ink_mat=mlib.ink, ink_thick=0.004, subdiv=0)
        build_damian(mlib, variant=var, loc=(px, 0, 0.04), rot=(0, 0, rz))

    for name, loc, rot_deg, energy, col, sz in [
        ('KeyLight', (3.2, -5.0, 4.0), (56, 0, 30), 520, '#fff2e4', 3.2),
        ('FillLight', (-3.8, -4.2, 2.2), (72, 0, -40), 120, '#8cb4ff', 4.5),
        ('RimLight', (0.0, 3.6, 3.0), (-54, 0, 180), 260, '#ffc799', 4.0),
    ]:
        ld = bpy.data.lights.new(name, type='AREA')
        ld.energy = energy
        ld.color = hexc(col)[:3]
        ld.size = sz
        lo = bpy.data.objects.new(name, ld)
        S.collection.objects.link(lo)
        lo.location = loc
        lo.rotation_euler = tuple(math.radians(a) for a in rot_deg)

    cam_d = bpy.data.cameras.new('Cam')
    cam_d.lens = 50
    cam = bpy.data.objects.new('Cam', cam_d)
    S.collection.objects.link(cam)
    cam.location = (0, -6.4, 1.12)
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = (Vector((0, 0, 0.98)) - cam.location).to_track_quat('-Z', 'Y')
    S.camera = cam
    return S


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'damian_3d_render.png')
    if '--out' in argv:
        out = os.path.abspath(argv[argv.index('--out') + 1])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = setup_scene_and_build(clear_existing=False)
    S.render.filepath = out
    bpy.ops.render.render(write_still=True)
    print('Rendered:', out)
