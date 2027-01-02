"""Procedural fur groom with Geometry Nodes hair curves.

Replaces plain particle hair (every strand shooting straight out of the skin, which reads as a
pom-pom) with a groom like a studio pipeline's:
  * strands leave the skin along the normal, then lay down along a comb direction (gravity flow
    across the surface, swept back on top of the head);
  * guide clumps: each strand's tip is pulled toward its nearest clump strand, so the coat breaks
    into soft locks instead of a uniform haze;
  * per-strand random length, low-frequency direction noise and fine frizz;
  * root-to-tip taper and a per-strand random value plus a 'patch' value (read from a mesh
    attribute) stored on the curves for colour variation in the hair shader.

Density, length and patch come from float attributes on the mesh (vertex groups work), so the same
maps that clear the eyes and mouth keep working.
"""
import bpy


class G:
    """Tiny helper to build a node tree with readable code."""

    def __init__(self, ng):
        self.ng, self.n, self.l = ng, ng.nodes, ng.links

    def node(self, t, **props):
        nd = self.n.new(t)
        for k, v in props.items():
            setattr(nd, k, v)
        return nd

    def link(self, a, b):
        self.l.new(a, b)

    def put(self, sock, v):
        if hasattr(v, 'links') or hasattr(v, 'is_output'):
            self.l.new(v, sock)
        else:
            sock.default_value = v

    def math(self, op, a, b=None, c=None):
        nd = self.node('ShaderNodeMath', operation=op)
        for i, x in enumerate((a, b, c)):
            if x is not None:
                self.put(nd.inputs[i], x)
        return nd.outputs[0]

    def vmath(self, op, a, b=None, c=None, out='Vector'):
        nd = self.node('ShaderNodeVectorMath', operation=op)
        for i, x in enumerate((a, b, c)):
            if x is not None:
                self.put(nd.inputs[i], x)
        return nd.outputs[out]

    def scale(self, v, s):
        nd = self.node('ShaderNodeVectorMath', operation='SCALE')
        self.put(nd.inputs[0], v)
        self.put(nd.inputs['Scale'], s)
        return nd.outputs['Vector']

    def attr(self, name, vec=False):
        nd = self.node('GeometryNodeInputNamedAttribute', data_type='FLOAT_VECTOR' if vec else 'FLOAT')
        nd.inputs['Name'].default_value = name
        return nd.outputs['Attribute']

    def store(self, geo, name, val, vec=False, domain='POINT'):
        nd = self.node('GeometryNodeStoreNamedAttribute', data_type='FLOAT_VECTOR' if vec else 'FLOAT', domain=domain)
        self.link(geo, nd.inputs['Geometry'])
        nd.inputs['Name'].default_value = name
        self.put(nd.inputs['Value'], val)
        return nd.outputs['Geometry']

    def rand(self, lo, hi, seed):
        nd = self.node('FunctionNodeRandomValue', data_type='FLOAT')
        en = [s for s in nd.inputs if s.enabled]
        en[0].default_value, en[1].default_value = lo, hi
        en[3].default_value = seed
        return [s for s in nd.outputs if s.enabled][0]

    def combine(self, x, y, z):
        nd = self.node('ShaderNodeCombineXYZ')
        for i, v in enumerate((x, y, z)):
            self.put(nd.inputs[i], v)
        return nd.outputs[0]

    def noise(self, vec, scale, detail=2.0):
        nd = self.node('ShaderNodeTexNoise')
        self.link(vec, nd.inputs['Vector'])
        nd.inputs['Scale'].default_value = scale
        nd.inputs['Detail'].default_value = detail
        return nd.outputs['Color']


def add_groom(obj, material, *, density, length, comb=0.55, sweep_back=0.35, clump=0.55, clump_density=None,
              frizz=0.18, wave=0.10, radius=0.0042, points=7, seed=0, length_attr='len', density_attr='density',
              patch_attr=None, keep_mesh=True, cutters=(), cut_margin=0.012, flow_vec=None, curl=0.0, curl_turns=4.0):
    """Add a Geometry Nodes groom to obj. density in strands per unit area (object space)."""
    ng = bpy.data.node_groups.new(f'Groom_{obj.name}', 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    g = G(ng)
    gin = g.node('NodeGroupInput')
    gout = g.node('NodeGroupOutput')
    # Cycles renders strands only from a hair-curves object, so the groom lives on its own Curves
    # object parented to the skin at identity, reading the skin mesh in its local space.
    oi = g.node('GeometryNodeObjectInfo', transform_space='ORIGINAL')
    oi.inputs['Object'].default_value = obj
    mesh = oi.outputs['Geometry']

    dens_map = g.attr(density_attr)
    has_dens = g.n[-1].outputs['Exists']
    dens_f = g.node('GeometryNodeSwitch', input_type='FLOAT')
    g.link(has_dens, dens_f.inputs['Switch'])
    dens_f.inputs['False'].default_value = 1.0
    g.link(dens_map, dens_f.inputs['True'])

    # ---- strand roots
    dist = g.node('GeometryNodeDistributePointsOnFaces', distribute_method='RANDOM')
    g.link(mesh, dist.inputs['Mesh'])
    g.put(dist.inputs['Density'], g.math('MULTIPLY', dens_f.outputs[0], density))
    dist.inputs['Seed'].default_value = seed
    pts = dist.outputs['Points']
    pos = g.node('GeometryNodeInputPosition').outputs[0]
    pts = g.store(pts, 'root', pos, vec=True)
    pts = g.store(pts, 'nrm', dist.outputs['Normal'], vec=True)
    pts = g.store(pts, 'rnd', g.rand(0.0, 1.0, seed + 11))

    # cutters (eyes, mouth, lips): drop roots that sit inside them or right at their surface.
    # Evaluated every frame, so the coat opens and closes with the lip-sync mouth.
    sel = None
    for cobj in cutters:
        coi = g.node('GeometryNodeObjectInfo', transform_space='RELATIVE')
        coi.inputs['Object'].default_value = cobj
        cgeo = coi.outputs['Geometry']
        here = g.node('GeometryNodeInputPosition').outputs[0]
        prox = g.node('GeometryNodeProximity')
        g.link(cgeo, prox.inputs['Geometry'])
        g.link(here, prox.inputs['Sample Position'])
        sns = g.node('GeometryNodeSampleNearestSurface', data_type='FLOAT_VECTOR')
        g.link(cgeo, sns.inputs['Mesh'])
        g.link(g.node('GeometryNodeInputNormal').outputs[0], sns.inputs['Value'])
        g.link(here, sns.inputs['Sample Position'])
        side = g.vmath('DOT_PRODUCT', g.vmath('SUBTRACT', here, prox.outputs['Position']), sns.outputs['Value'], out='Value')
        # an open mesh (mouth cavity) splits space in half, so only trust 'inside' close to the cutter
        inside = g.math('MINIMUM', g.math('LESS_THAN', side, 0.0), g.math('LESS_THAN', prox.outputs['Distance'], 0.06))
        near = g.math('LESS_THAN', prox.outputs['Distance'], cut_margin)
        hit = g.math('MAXIMUM', inside, near)
        sel = hit if sel is None else g.math('MAXIMUM', sel, hit)
    if sel is not None:
        dl = g.node('GeometryNodeDeleteGeometry', domain='POINT')
        g.link(pts, dl.inputs['Geometry'])
        g.link(g.math('GREATER_THAN', sel, 0.5), dl.inputs['Selection'])
        pts = dl.outputs['Geometry']

    # ---- clump guides (sparser roots on the same surface)
    cdist = g.node('GeometryNodeDistributePointsOnFaces', distribute_method='RANDOM')
    g.link(mesh, cdist.inputs['Mesh'])
    g.put(cdist.inputs['Density'], g.math('MULTIPLY', dens_f.outputs[0], clump_density or density / 60.0))
    cdist.inputs['Seed'].default_value = seed + 7
    cpts = cdist.outputs['Points']

    # ---- one curve per root
    line = g.node('GeometryNodeCurvePrimitiveLine')
    line.inputs['Start'].default_value = (0, 0, 0)
    line.inputs['End'].default_value = (0, 0, 1)
    res = g.node('GeometryNodeResampleCurve')
    g.link(line.outputs[0], res.inputs['Curve'])
    res.inputs['Count'].default_value = points
    inst = g.node('GeometryNodeInstanceOnPoints')
    g.link(pts, inst.inputs['Points'])
    g.link(res.outputs[0], inst.inputs['Instance'])
    real = g.node('GeometryNodeRealizeInstances')
    g.link(inst.outputs[0], real.inputs['Geometry'])
    curves = real.outputs[0]

    # ---- shape every control point
    t = g.node('GeometryNodeSplineParameter').outputs['Factor']
    root = g.attr('root', vec=True)
    n = g.attr('nrm', vec=True)
    rnd = g.attr('rnd')
    lmap = g.attr(length_attr)
    lexists = g.n[-1].outputs['Exists']
    lsw = g.node('GeometryNodeSwitch', input_type='FLOAT')
    g.link(lexists, lsw.inputs['Switch'])
    lsw.inputs['False'].default_value = 1.0
    g.link(lmap, lsw.inputs['True'])
    L = g.math('MULTIPLY', g.math('MULTIPLY', lsw.outputs[0], length), g.math('ADD', 0.78, g.math('MULTIPLY', rnd, 0.34)))

    # comb flow: gravity projected onto the surface, swept back on the crown
    grav = g.combine(*(flow_vec if flow_vec is not None else (0.0, sweep_back, -1.0)))
    gproj = g.vmath('SUBTRACT', grav, g.scale(n, g.vmath('DOT_PRODUCT', grav, n, out='Value')))
    # low-frequency direction noise so the coat has parted, swirled areas
    dn = g.vmath('SUBTRACT', g.noise(root, 2.2, 1.0), (0.5, 0.5, 0.5))
    dn = g.vmath('SUBTRACT', dn, g.scale(n, g.vmath('DOT_PRODUCT', dn, n, out='Value')))
    flow = g.vmath('NORMALIZE', g.vmath('ADD', g.vmath('ADD', gproj, g.scale(dn, 1.6)), (0, 0, 1e-4)))

    # free strand: up out of the skin, then laid along the flow (t^2), slight wave
    tt = g.math('MULTIPLY', t, t)
    stand = g.scale(n, g.math('MULTIPLY', L, g.math('SUBTRACT', t, g.math('MULTIPLY', tt, comb * 0.45))))
    lay = g.scale(flow, g.math('MULTIPLY', L, g.math('MULTIPLY', tt, comb)))
    free = g.vmath('ADD', g.vmath('ADD', root, stand), lay)

    # clump: pull toward the nearest guide's copy of this shape
    near = g.node('GeometryNodeSampleNearest')
    g.link(cpts, near.inputs['Geometry'])
    g.link(root, near.inputs['Sample Position'])
    si = g.node('GeometryNodeSampleIndex', data_type='FLOAT_VECTOR', domain='POINT')
    g.link(cpts, si.inputs['Geometry'])
    g.link(g.node('GeometryNodeInputPosition').outputs[0], si.inputs['Value'])
    g.link(near.outputs['Index'], si.inputs['Index'])
    croot = si.outputs['Value']
    cfree = g.vmath('ADD', free, g.vmath('SUBTRACT', croot, root))
    cf = g.math('MULTIPLY', g.math('POWER', t, 0.9), g.math('ADD', clump * 0.75, g.math('MULTIPLY', rnd, clump * 0.5)))
    shaped = g.vmath('ADD', free, g.scale(g.vmath('SUBTRACT', cfree, free), g.math('MINIMUM', cf, 0.95)))

    # wave + frizz, both growing toward the tip
    wv = g.vmath('SUBTRACT', g.noise(g.vmath('ADD', root, g.scale(n, g.math('MULTIPLY', t, 3.0))), 9.0, 1.0), (0.5, 0.5, 0.5))
    fz = g.vmath('SUBTRACT', g.noise(g.vmath('ADD', root, g.scale(n, t)), 60.0, 0.0), (0.5, 0.5, 0.5))
    jit = g.vmath('ADD', g.scale(wv, g.math('MULTIPLY', L, wave * 2)), g.scale(fz, g.math('MULTIPLY', L, frizz)))
    shaped = g.vmath('ADD', shaped, g.scale(jit, t))
    if curl > 0.0:
        # coily hair: a helix around the strand, phase random per strand, easing in from the root
        u = g.vmath('NORMALIZE', g.vmath('CROSS_PRODUCT', n, g.combine(0.31, 0.53, 0.79)))
        v = g.vmath('CROSS_PRODUCT', n, u)
        ang = g.math('ADD', g.math('MULTIPLY', g.math('MULTIPLY', t, curl_turns), 6.2831853), g.math('MULTIPLY', rnd, 6.2831853))
        rr = g.math('MULTIPLY', curl, g.math('MINIMUM', 1.0, g.math('MULTIPLY', t, 5.0)))
        hel = g.vmath('ADD', g.scale(u, g.math('MULTIPLY', g.math('COSINE', ang), rr)), g.scale(v, g.math('MULTIPLY', g.math('SINE', ang), rr)))
        shaped = g.vmath('ADD', shaped, hel)

    sp = g.node('GeometryNodeSetPosition')
    g.link(curves, sp.inputs['Geometry'])
    g.link(shaped, sp.inputs['Position'])
    rad = g.node('GeometryNodeSetCurveRadius')
    g.link(sp.outputs[0], rad.inputs['Curve'])
    g.put(rad.inputs['Radius'], g.math('MULTIPLY', radius, g.math('SUBTRACT', 1.0, g.math('MULTIPLY', t, 0.88))))
    geo = rad.outputs[0]
    # attributes for the shader: per-strand random and colour patch
    geo = g.store(geo, 'strand_rnd', g.attr('rnd'), domain='CURVE')
    if patch_attr:
        pts_patch = g.attr(patch_attr)
    else:
        pts_patch = 0.0
    geo = g.store(geo, 'patch', pts_patch, domain='CURVE')
    mat = g.node('GeometryNodeSetMaterial')
    g.link(geo, mat.inputs['Geometry'])
    mat.inputs['Material'].default_value = material
    out_geo = mat.outputs[0]
    g.link(out_geo, gout.inputs[0])

    hc = bpy.data.hair_curves.new(f'Hair_{obj.name}')
    hc.materials.append(material)
    hob = bpy.data.objects.new(f'Hair_{obj.name}', hc)
    bpy.context.scene.collection.objects.link(hob)
    hob.parent = obj
    mod = hob.modifiers.new('Groom', 'NODES')
    mod.node_group = ng
    # strand count changes from frame to frame (cutters follow the lip sync), so Cycles can't match
    # strands across the shutter: motion blur on the groom smears into ribbons. The skin keeps its blur.
    hob.cycles.use_motion_blur = False
    return hob
