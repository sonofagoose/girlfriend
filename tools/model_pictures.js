// Draws the 3D model for model/: from outside, pulled apart, and cut through. The shapes, their places and what each is made of come from
// the CAD tool; the numbers and the names from the parts list in the spec.
//
// Usage: node tools/model_pictures.js BUILT.json [outside|apart|cut]...
// BUILT.json is what the CAD tool writes with --built. Needs Node with Playwright, and the package three, wherever NODE_PATH looks.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const { loadSpec, wrap } = require('./spec.js'), SPEC = loadSpec();
const OUT = process.env.OUT || path.join(__dirname, '..', 'model');
const INK = '#1a1a1e', LINE = '#b3390a', PAPER = '#fbfaf6', FONT = 'Inter, sans-serif';

const [, , file, ...asked] = process.argv;
const stop = (...words) => { console.error(...words); process.exit(1); };
if (!file) stop('Say which file the CAD tool wrote with --built.');
const built = JSON.parse(fs.readFileSync(file, 'utf8'));
const kin = (name) => name.replace(/\[\d+\]$/, '').split('.')[0];
const bodies = built.bodies.map((b) => { const name = b.id.split('#')[1]; return { name, kin: kin(name), file: b.file.replace(/\.part$/, ''), matrix: b.matrix, color: b.color, material: b.material || '', shape: b.shape }; });
const LIGHT = /LED light/, PRINT = /\bink\b|Laser mark/i;
const lineOf = {}, partOf = {}; for (const p of SPEC.parts) for (const f of p.shapes || []) lineOf[f] = p;   // a shape's file stands in one line of the parts list
for (const b of bodies) if (lineOf[b.file]) partOf[b.kin] = lineOf[b.file];
const strays = [...new Set(bodies.filter((b) => !partOf[b.kin] && !LIGHT.test(b.material)).map((b) => b.kin))];
if (strays.length) stop('In the model, but in no line of the parts list:', strays.join(', '));
const short = (p) => p.part.split(/[:,]/)[0].replace(/ (with its word|under each white key|along each plate's long edges|and its light)$/, '');
const number = (p) => p.id.slice(2);

// ---- pulled apart: how far each piece moves from its place, in mm. The hood's pieces also move along the way its face looks.
const T = SPEC.hood.slope_degrees * Math.PI / 180, hood = (d) => [0, -Math.sin(T) * d, Math.cos(T) * d + 354];
const APART = [
  [/^feet$/, [0, 0, -40]], [/^(body|front_mat|\w+_words|board_screws)$/, [0, 0, 0]], [/^lead_clip$/, [-24, 0, 0]],
  [/^cheek_right$/, [36, 0, 0]], [/^cheek_left$/, [-36, 0, 0]],
  [/^battery_tray$/, [0, 0, 74]], [/^battery$/, [0, 0, 92]], [/^battery_(lid|film|strip)$/, [0, 0, 110]],
  [/^(main_board|mic_socket|mic_board|large_sockets|small_sockets|usb_socket|volts_switch|power_\w+|heat_pad|cable_main|cable_screen)$/, [0, 34, 92]], [/^socket_(nuts|screws)$/, [0, 58, 92]],
  [/^(front_board|back_board|cable_front)$/, [0, 0, 230]],
  [/^((front|back)_plate|(front|back)_landings\w*|gaskets|\w*switches|stems|rails|wires|bearing|wave_spring|clip|tapper|hub|wheel_magnet)$/, [0, 0, 283]],
  [/^magnets$/, [0, 0, 330]], [/^(\w_keys|g_end_keys|(\w+_)?lines|(front|back)_sharps|tabs|word_\w+|deck\w*|wheel_(glow|dots)|\w+_(glow|dim)|kind_glows)$/, [0, 0, 348]], [/^wheel(_art)?$/, [0, 0, 366]],
  [/^(screen|picture|cable_lights)$/, hood(8)], [/^(light_board|knob_domes)$/, hood(22)], [/^(light_mask|knob_bearings|halo_\w+|ring_\w+|beat_\w+)$/, hood(56)], [/^hood_strips$/, hood(74)], [/^(hood_face|sunburst)$/, hood(90)],
  [/^knob_(magnets|washers)$/, hood(116)], [/^knobs$/, hood(134)],
];
const APART_BY_SIDE = [[/^end_screws/, 62]];   // these go out to whichever side they stand on
function moved(b) {
  const side = APART_BY_SIDE.find(([re]) => re.test(b.name)), out = Math.sign(b.matrix[12]);
  if (side) return [out * side[1], 0, 0];
  const hit = APART.find(([re]) => re.test(b.kin)); return hit ? hit[1] : stop('Nowhere to pull', b.name);
}
const LABELS = {
  left: ['knobs', 'knob_washers', 'hood_face', 'knob_bearings', 'back_sharps', 'c_keys', 'lines', 'magnets', 'back_switches', 'gaskets', 'wires', 'front_landings', 'back_board', 'front_board', 'battery', 'mic_board', 'mic_socket', 'body', 'front_mat'],
  right: ['knob_magnets', 'hood_strips', 'light_mask', 'light_board', 'screen', 'wheel', 'deck', 'tabs', 'tab_lines', 'front_plate', 'hub', 'tapper', 'cable_front', 'large_sockets', 'small_sockets', 'usb_socket', 'main_board', 'power_key', 'battery_tray', 'cheek_right', 'end_screws', 'feet'],
};
for (const n of [...LABELS.left, ...LABELS.right]) if (!bodies.some((b) => b.kin === n)) stop('A label names a piece the model has not got:', n);
if (new Set([...LABELS.left, ...LABELS.right].map((n) => partOf[n].id)).size !== LABELS.left.length + LABELS.right.length) stop('Two labels name one line of the parts list.');

const PAGE = `<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;background:${PAPER};overflow:hidden}canvas{display:block}svg{position:absolute;left:0;top:0;font-family:${FONT}}</style>
<script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/"}}</script></head><body></body></html>`;

// ---- in the browser: the pieces as solid things in light. Gives back, for each label, a spot on the picture where that piece is seen.
async function draw({ bodies, shapes, view, W, H, moves, labels }) {
  const THREE = await import('three'), { RoomEnvironment } = await import('three/addons/environments/RoomEnvironment.js');
  const bytes = (b64) => Uint8Array.from(atob(b64), (c) => c.charCodeAt(0)).buffer, V = (...a) => new THREE.Vector3(...a);
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(devicePixelRatio); renderer.setSize(W, H); renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene(); scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.03).texture;
  scene.environmentIntensity = view.room ?? 0.5; scene.environmentRotation = new THREE.Euler(Math.PI / 2, 0, 0.5);
  const geometries = {}, geometry = (id) => geometries[id] ||= (() => { const s = shapes[id], g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(bytes(s.positions)), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(bytes(s.normals)), 3)); g.setIndex(new THREE.BufferAttribute(new Uint32Array(bytes(s.indices)), 1)); return g; })();
  const materials = {}, solid = (o) => new THREE.MeshPhysicalMaterial(o), behindFace = (b) => /^(halo|ring|beat|picture)/.test(b.kin);
  const material = (b) => materials[b.material + b.color + behindFace(b)] ||= (() => {
    const m = b.material, color = b.color;
    if (/anodized/.test(m)) return solid({ color: view.edges ? '#34363b' : '#1d1e21', metalness: 0.7, roughness: 0.5 });
    if (/fluorescent/.test(m)) return solid({ color: '#ff5a1f', emissive: '#ff5a1f', emissiveIntensity: 0.26, roughness: 0.55, specularIntensity: 0.35, envMapIntensity: 0.5, toneMapped: false });
    if (/LED light/.test(m)) return solid({ transparent: behindFace(b), opacity: behindFace(b) ? view.through : 1, color: '#000000', emissive: color, roughness: 0.8, specularIntensity: 0, envMapIntensity: 0, toneMapped: false });
    if (/lead-free brass|Gold ink/.test(m)) return solid({ color: '#c8963e', metalness: 1, roughness: /Gold/.test(m) ? 0.45 : 0.26, emissive: '#c8963e', emissiveIntensity: /Gold/.test(m) || view.edges ? 0.3 : 0 });
    if (/^Clear acrylic/.test(m)) return solid({ color: '#e8eef0', transparent: true, opacity: 0.2, roughness: 0.04, clearcoat: 1, clearcoatRoughness: 0.04 });
    if (/dark tint/.test(m)) return solid({ color: '#060608', transparent: true, opacity: view.face, roughness: 0.08, clearcoat: 0.6, clearcoatRoughness: 0.05, envMapIntensity: 0.5, depthWrite: false });
    if (/Smoked acrylic/.test(m)) return solid({ color: '#131417', roughness: 0.14, clearcoat: 0.7, envMapIntensity: 0.6 });
    if (/smoked/.test(m)) return solid({ color: '#070708', roughness: 0.6, specularIntensity: 0.25, envMapIntensity: 0.3 });      // a line that is black until it lights
    if (/Milky/.test(m)) return solid({ color, roughness: 0.42, emissive: color, emissiveIntensity: 0.08 });
    if (/circuit board/.test(m)) return solid({ color: view.edges ? '#454b57' : '#1b1d22', roughness: 0.55, clearcoat: 0.3 });
    if (/steel|nickel|Neodymium/i.test(m) && !/black|half hard/.test(m)) return solid({ color, metalness: 1, roughness: 0.32 });
    if (/charcoal/.test(m)) return solid({ color: '#2b2c30', roughness: 0.48 });
    return solid({ color, roughness: 0.6 });
  })();
  const all = new THREE.Box3(), outlines = {}, meshes = [];
  for (const b of bodies) {
    const mesh = new THREE.Mesh(geometry(b.shape), material(b)), m = new THREE.Matrix4().fromArray(b.matrix); if (moves) m.premultiply(new THREE.Matrix4().makeTranslation(...moves[b.name]));
    mesh.matrixAutoUpdate = false; mesh.matrix.copy(m); mesh.updateMatrixWorld(true); mesh.userData = b; meshes.push(mesh); scene.add(mesh); all.expandByObject(mesh);
    mesh.renderOrder = behindFace(b) ? 2 : 0; const clear = mesh.material.transparent; mesh.castShadow = !clear && !/LED/.test(b.material); mesh.receiveShadow = !clear;
    if (view.edges && !/\bink\b|\bLED\b|\bmark\b/i.test(b.material)) {
      const dark = new THREE.Color(b.color).getHSL({}).l < 0.42;
      const l = new THREE.LineSegments(outlines[b.shape] ||= new THREE.EdgesGeometry(geometry(b.shape), 28), new THREE.LineBasicMaterial({ color: dark ? '#9a9da6' : '#3a3b40', transparent: true, opacity: dark ? 0.5 : 0.4 }));
      l.matrixAutoUpdate = false; l.matrix.copy(m); scene.add(l);
    }
  }
  const mid = all.getCenter(V()), size = all.getSize(V()).length();
  const ground = view.floor && new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.ShadowMaterial({ opacity: 0.42 })); if (ground) { ground.position.z = all.min.z; ground.receiveShadow = true; scene.add(ground); }
  const sun = new THREE.DirectionalLight('#fff6e8', view.sun ?? 2.1); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.25; sun.shadow.radius = 6;
  Object.assign(sun.shadow.camera, { left: -size * 0.6, right: size * 0.6, top: size * 0.6, bottom: -size * 0.6, near: 1, far: size * 4 }); sun.target.position.copy(mid); scene.add(sun, sun.target);
  const fill = new THREE.DirectionalLight('#dfe8ff', 0.5); fill.position.copy(mid).addScaledVector(V(1, -0.6, 0.5), size); fill.target = sun.target; scene.add(fill);
  const from = V(...view.from).normalize(), look = mid.clone().add(V(...(view.shift || [0, 0, 0])));
  const cam = view.fov ? new THREE.PerspectiveCamera(view.fov, W / H, 10, size * 12) : new THREE.OrthographicCamera(-1, 1, 1, -1, 1, size * 6);
  cam.position.copy(look).addScaledVector(from, view.away || size * 2.5); cam.up.set(0, 0, 1); cam.lookAt(look); cam.updateMatrixWorld(true);
  if (!view.fov) {   // no vanishing point: the picture fills the room that the labels leave it
    const lo = V(1e9, 1e9, 0), hi = V(-1e9, -1e9, 0), q = V(), toCam = cam.matrixWorldInverse.copy(cam.matrixWorld).invert();
    for (const mesh of meshes) { const at = mesh.geometry.attributes.position; for (let i = 0; i < at.count; i += 3) { q.fromBufferAttribute(at, i).applyMatrix4(mesh.matrix).applyMatrix4(toCam); lo.min(q); hi.max(q); } }
    const k = Math.max((hi.x - lo.x) / (W - 2 * view.sides), (hi.y - lo.y) / (H - 2 * view.ends)), x = (lo.x + hi.x) / 2, y = (lo.y + hi.y) / 2;
    Object.assign(cam, { left: x - W * k / 2, right: x + W * k / 2, top: y + H * k / 2, bottom: y - H * k / 2 }); cam.updateProjectionMatrix();
  }
  const sunAt = (i, n, spread) => { const a = i * 2.399963, r = spread * Math.sqrt((i + 0.5) / n); sun.position.copy(mid).addScaledVector(V(...view.light).normalize().add(V(Math.cos(a) * r, Math.sin(a) * r, 0)).normalize(), size * 1.6); };
  const sheet = (k) => { const c = document.createElement('canvas'); c.width = W * devicePixelRatio * k; c.height = H * devicePixelRatio * k; return [c, c.getContext('2d')]; };
  const [paper, g] = sheet(1); g.fillStyle = getComputedStyle(document.body).backgroundColor; g.fillRect(0, 0, paper.width, paper.height);
  // the shadow on the table, drawn by itself, small and from many suns, then softened, so it has no steps in it
  if (ground) {
    const [cs, gs] = sheet(0.5), n = 36, kept = []; renderer.setPixelRatio(devicePixelRatio * 0.5); sun.shadow.mapSize.set(1024, 1024);
    scene.traverse((o) => { if (o !== ground && (o.isMesh || o.isLineSegments)) { kept.push([o, o.material]); o.material = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false }); } });
    for (let i = 0; i < n; i++) { sunAt(i, n, 0.55); renderer.render(scene, cam); gs.globalCompositeOperation = 'lighter'; gs.globalAlpha = 1 / n; gs.drawImage(renderer.domElement, 0, 0); }
    for (const [o, m] of kept) o.material = m;
    ground.visible = false; g.filter = `blur(${5 * devicePixelRatio}px)`; g.drawImage(cs, 0, 0, paper.width, paper.height); g.filter = 'none';
    sun.shadow.map.dispose(); sun.shadow.map = null; sun.shadow.mapSize.set(4096, 4096); renderer.setPixelRatio(devicePixelRatio);
  }
  // the thing itself, from a few slightly different suns and a hair's breadth apart, for soft shadows and clean edges
  const n = view.suns, [ct, gt] = sheet(1);
  for (let i = 0; i < n; i++) {
    sunAt(i, n, view.spread ?? 0.3); cam.setViewOffset(W, H, ((i * 0.5698) % 1 - 0.5) * 0.5, ((i * 0.7549) % 1 - 0.5) * 0.5, W, H); renderer.render(scene, cam);
    gt.globalCompositeOperation = 'lighter'; gt.globalAlpha = 1 / n; gt.drawImage(renderer.domElement, 0, 0);
  }
  g.drawImage(ct, 0, 0); paper.style.cssText = `width:${W}px;height:${H}px`; renderer.domElement.remove(); document.body.prepend(paper);
  cam.clearViewOffset(); cam.updateProjectionMatrix();
  // where a label points: the seen spot of the piece nearest to the label's side, a little way in from its edge
  const ray = new THREE.Raycaster(), things = meshes.filter((m) => !/\bink\b|\bLED\b|\bmark\b/i.test(m.userData.material)), solidOnes = things.filter((m) => !m.material.transparent), out = {};
  const seen = (x, y, kin, clear) => { ray.setFromCamera(new THREE.Vector2(x / W * 2 - 1, 1 - y / H * 2), cam); const hit = ray.intersectObjects(clear ? things : solidOnes, false)[0]; return hit && hit.object.userData.kin === kin; };
  for (const [side, kins] of Object.entries(labels || {})) for (const kin of kins) {
    const spots = [];
    for (const mesh of meshes.filter((m) => m.userData.kin === kin)) {
      const at = mesh.geometry.attributes.position, step = Math.max(1, Math.floor(at.count / 300)), own = []; let cx = 0, cy = 0;
      for (let i = 0; i < at.count; i += step) { const q = V().fromBufferAttribute(at, i).applyMatrix4(mesh.matrix).project(cam), p = [(q.x + 1) / 2 * W, (1 - q.y) / 2 * H]; own.push(p); cx += p[0]; cy += p[1]; }
      cx /= own.length; cy /= own.length;
      for (const [x, y] of own) for (const inwards of [7, 16, 30]) { const d = Math.hypot(cx - x, cy - y) || 1, k = Math.min(inwards, d * 0.5) / d; spots.push([x + (cx - x) * k, y + (cy - y) * k]); }
    }
    spots.sort((a, b) => side === 'left' ? a[0] - b[0] : b[0] - a[0]);
    const clear = meshes.find((m) => m.userData.kin === kin).material.transparent; out[kin] = spots.find(([x, y]) => seen(x, y, kin, clear)) || null;
  }
  return out;
}

async function solid(name, W, H, view, { moves, labels, over } = {}) {
  const three = path.dirname(path.dirname(require.resolve('three')));
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  p.on('pageerror', (e) => { console.error(e.message); process.exitCode = 1; });
  await p.route('http://model/**', (r) => { const at = new URL(r.request().url()).pathname; return at === '/' ? r.fulfill({ contentType: 'text/html', body: PAGE }) : r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(path.join(three, at.replace('/three/', ''))) }); });
  await p.goto('http://model/'); const spots = await p.evaluate(draw, { bodies, shapes: built.shapes, view, W, H, moves, labels });
  if (over) await p.evaluate((s) => document.body.insertAdjacentHTML('beforeend', s), over(spots, W, H));
  await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: path.join(OUT, `${name}.png`) }); await b.close(); console.log('drawn', `${name}.png`);
}

// as near as they can be to where they would like to be, in the same order, and never closer than the gap, or than each one's own room
function spread(wanted, gap, lo, hi) {
  const from = wanted.map((_, i) => Array.isArray(gap) ? gap.slice(1, i + 1).reduce((s, g, j) => s + (g + gap[j]) / 2, 0) : i * gap);
  const blocks = []; wanted.forEach((w, i) => { let b = { sum: w - from[i], n: 1 }; while (blocks.length && blocks.at(-1).sum / blocks.at(-1).n > b.sum / b.n) { const a = blocks.pop(); b = { sum: a.sum + b.sum, n: a.n + b.n }; } blocks.push(b); });
  const out = blocks.flatMap((b) => Array(b.n).fill(b.sum / b.n)).map((v, i) => v + from[i]);
  return out.map((v, i) => Math.min(Math.max(v, lo + from[i]), hi - (from.at(-1) - from[i])));
}

function named(spots, W, H) {
  let s = ''; const size = 20, room = 268;
  for (const [side, kins] of Object.entries(LABELS)) {
    const hidden = kins.filter((k) => !spots[k]); if (hidden.length) stop('Hidden in this view, so a label has nothing to point at:', hidden.join(', '));
    const list = kins.map((k) => ({ p: partOf[k], at: spots[k], rows: wrap(short(partOf[k]), 20) })).sort((a, b) => a.at[1] - b.at[1]);
    const ys = spread(list.map((l) => l.at[1]), list.map((l) => 19 + 22.4 * l.rows.length), 40, H - 40), left = side === 'left', x = left ? room : W - room, d = left ? 1 : -1;
    list.forEach((l, i) => {
      const y = ys[i], bend = left ? Math.min(x + 34, l.at[0]) : Math.max(x - 34, l.at[0]), top = y + size * 0.36 - (l.rows.length - 1) * size * 0.56;
      s += `<path d="M${x + 10 * d} ${y}L${bend} ${y}L${l.at[0]} ${l.at[1]}" fill="none" stroke="${LINE}" stroke-width="1.3"/><circle cx="${l.at[0]}" cy="${l.at[1]}" r="3.4" fill="${LINE}" stroke="${PAPER}" stroke-width="1"/>`;
      const words = (from, anchor) => l.rows.map((r, j) => `<tspan x="${from}" dy="${j ? size * 1.12 : 0}">${r}</tspan>`).join('');
      s += `<text x="${left ? 14 : x + 40}" y="${top}" font-size="${size}" fill="${INK}" text-anchor="start">${words(left ? 48 : x + 40)}</text><text x="${left ? 14 : x + 6}" y="${top}" font-size="${size}" font-weight="700" fill="${LINE}">${number(l.p)}</text>`;
    });
  }
  return `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${s}</svg>`;
}

// ---- cut through: the pieces' own shapes where a plane across the instrument meets them, as flat outlines [y, z]
const floats = (b64, Kind) => { const b = Buffer.from(b64, 'base64'); return new Kind(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); }, shapes = {};
function slice(b, x0) {
  const s = shapes[b.shape] ||= { at: floats(built.shapes[b.shape].positions, Float32Array), tri: floats(built.shapes[b.shape].indices, Uint32Array) }, m = b.matrix, P = [];
  for (let i = 0; i < s.at.length; i += 3) { const [x, y, z] = [s.at[i], s.at[i + 1], s.at[i + 2]]; P.push([0, 1, 2].map((a) => m[a] * x + m[4 + a] * y + m[8 + a] * z + m[12 + a])); }
  const cross = (p, q) => { if (p[0] > q[0] || (p[0] === q[0] && (p[1] > q[1] || (p[1] === q[1] && p[2] > q[2])))) [p, q] = [q, p]; const t = (x0 - p[0]) / (q[0] - p[0]); return [p[1] + (q[1] - p[1]) * t, p[2] + (q[2] - p[2]) * t]; };
  const key = (p) => p.map((v) => Math.round(v * 2000)).join(), ends = new Map(), add = (k, e) => ends.has(k) ? ends.get(k).push(e) : ends.set(k, [e]);
  for (let i = 0; i < s.tri.length; i += 3) {
    const t = [P[s.tri[i]], P[s.tri[i + 1]], P[s.tri[i + 2]]], at = [];
    for (let k = 0; k < 3; k++) { const p = t[k], q = t[(k + 1) % 3]; if ((p[0] < x0) !== (q[0] < x0)) at.push(cross(p, q)); }
    if (at.length === 2 && key(at[0]) !== key(at[1])) { const e = { a: at[0], b: at[1] }; add(key(e.a), e); add(key(e.b), e); }
  }
  const loops = [];
  for (const list of ends.values()) for (const first of list) {
    if (first.used) continue; first.used = true; const loop = [first.a, first.b];
    for (;;) { const k = key(loop.at(-1)), next = (ends.get(k) || []).find((e) => !e.used); if (!next) break; next.used = true; loop.push(key(next.a) === k ? next.b : next.a); }
    if (loop.length > 3) loops.push(loop);
  }
  return loops;
}
// the roomiest spot inside an outline, and how much room it has
function roomiest(loops, y0, y1) {
  const lines = loops.flatMap((l) => l.map((p, i) => [p, l[(i + 1) % l.length]])), ys = loops.flat().map((p) => p[0]), zs = loops.flat().map((p) => p[1]);
  const lo = [Math.max(Math.min(...ys), y0), Math.min(...zs)], hi = [Math.min(Math.max(...ys), y1), Math.max(...zs)]; let best = { room: 0 };
  const inside = (y, z) => lines.reduce((odd, [a, b]) => (a[1] > z) !== (b[1] > z) && y < a[0] + (z - a[1]) * (b[0] - a[0]) / (b[1] - a[1]) ? !odd : odd, false);
  const off = (y, z) => Math.min(y - y0, y1 - y, ...lines.map(([a, b]) => { const dy = b[0] - a[0], dz = b[1] - a[1], t = Math.max(0, Math.min(1, ((y - a[0]) * dy + (z - a[1]) * dz) / (dy * dy + dz * dz || 1))); return Math.hypot(a[0] + t * dy - y, a[1] + t * dz - z); }));
  for (let i = 0.5; i < 48; i++) for (let j = 0.5; j < 24; j++) { const y = lo[0] + (hi[0] - lo[0]) * i / 48, z = lo[1] + (hi[1] - lo[1]) * j / 24; if (inside(y, z)) { const room = off(y, z); if (room > best.room) best = { room, at: [y, z] }; } }
  return best;
}
const F = SPEC.face, HOOD = SPEC.hood.starts_at - 0.4, K = F.knobs.x, near = 0.013;   // a hair off centre, so no face lies in the plane itself
const CUTS = [
  { says: 'Through a white key of each row, the battery, a knob and the microphone socket', at: [[-9, F.back_row.cap_y[0] + 0.3, F.front_row.naturals_x[1]], [F.back_row.cap_y[0] + 0.3, HOOD, F.back_row.naturals_x[1]], [HOOD, 170, K[1]]] },
  { says: 'Through the wheel, a sharp, the screen and the processor', at: [[-9, F.back_row.cap_y[0] + 0.3, F.wheel.centre[0]], [F.back_row.cap_y[0] + 0.3, HOOD, F.back_row.sharps_x[5]], [HOOD, 170, F.screen.centre_x]] },
];
const FLAT = [[/anodized/, '#8d929b'], [/half hard/, '#3e434b'], [/Silicone|foam/i, '#a795dd'], [/Polycarbonate and nylon/, '#c5cad3'], [/^Acetal$/, '#e9ebef'], [/charcoal/, '#55575e'], [/Milky/, '#f3e9d3'], [/cream/, '#efe0bd'], [/smoked poly|lightly smoked/, '#ffcf6b'], [/Acetal, black|Spring steel wire/, '#7a4a2a'], [/circuit board/, '#4f9a68'], [/Smoked acrylic/, '#6e6a75'],
  [/dark tint/, '#6e6a75'], [/Clear acrylic/, '#cfe3ea'], [/brass/, '#dba646'], [/acetal|Acetal/, '#fbf6e8'], [/Black ABS/, '#33343a'], [/Display glass/, '#27303f'], [/pouch cell/, '#9fc0e6'], [/Neodymium|Ferrite/, '#c2453a'], [/Glass-filled nylon/, '#7f838c'], [/steel|stainless|nickel|copper|paper|Polyimide|ABS/i, '#b7bcc4']];
const paint = (m) => (FLAT.find(([re]) => re.test(m)) || stop('No colour for', m))[1];
async function cut() {
  const W = 1500, S = 8.5, r = 15, X = (y) => 74 + (y + 2) * S, f = (n) => Math.round(n * 100) / 100, used = new Map(); let page = '';
  for (const [c, { says, at }] of CUTS.entries()) {
    const pieces = at.flatMap(([y0, y1, x]) => bodies.filter((b) => !LIGHT.test(b.material) && !PRINT.test(b.material)).map((b) => ({ b, y0, y1, loops: slice(b, x + near).filter((l) => l.some(([y]) => y > y0) && l.some(([y]) => y < y1)) })).filter((q) => q.loops.length));
    const top = (y) => Math.max(...pieces.flatMap((q) => q.loops.flat().filter((p) => Math.abs(p[0] - y) < 5 && p[0] > q.y0 && p[0] < q.y1).map((p) => p[1])), 13), H = 66 * S + 40, Z = (z) => H - 30 - (z + 12) * S;
    let s = at.map(([y0, y1], i) => `<clipPath id="c${c}${i}"><rect x="${f(X(y0))}" y="0" width="${f((y1 - y0) * S + 0.8)}" height="${H}"/></clipPath>`).join('');
    for (const q of pieces) s += `<path clip-path="url(#c${c}${at.findIndex((a) => a[0] === q.y0)})" fill-rule="evenodd" fill="${paint(q.b.material)}" stroke="${INK}" stroke-width="0.7" stroke-linejoin="round" d="${q.loops.map((l) => `M${l.map((p) => `${f(X(p[0]))} ${f(Z(p[1]))}`).join('L')}Z`).join('')}"/>`;
    // one number for each line of the parts list, at its roomiest piece; above or below, whichever is nearer
    const best = new Map(); for (const q of pieces) { const p = partOf[q.b.kin], spot = roomiest(q.loops, q.y0, q.y1); if (spot.room > 0.16 && spot.room > (best.get(p)?.room || 0)) best.set(p, spot); }
    const rows = { up: [], down: [] }; for (const [p, { at: a }] of best) { used.set(p.id, p); rows[top(a[0]) - a[1] < a[1] + 2.5 ? 'up' : 'down'].push({ p, a }); }
    for (const [way, list] of Object.entries(rows)) {
      list.sort((a, b) => a.a[0] - b.a[0]); const xs = spread(list.map((l) => X(l.a[0])), r * 2 + 5, r + 6, W - r - 6);
      const heights = xs.map((x) => way === 'up' ? Z(top((x - 74) / S - 2)) - 40 : Z(-9)); if (way === 'up') for (let i = 1; i < xs.length; i++) if (Math.abs(heights[i] - heights[i - 1]) < 14) heights[i] = heights[i - 1];
      list.forEach((l, i) => { const [x, y] = [xs[i], heights[i]]; s += `<path d="M${f(x)} ${f(y)}L${f(X(l.a[0]))} ${f(Z(l.a[1]))}" stroke="${LINE}" stroke-width="1.1"/><circle cx="${f(X(l.a[0]))}" cy="${f(Z(l.a[1]))}" r="2.8" fill="${LINE}" stroke="${PAPER}" stroke-width="0.8"/><circle cx="${f(x)}" cy="${f(y)}" r="${r}" fill="${PAPER}" stroke="${LINE}" stroke-width="1.3"/><text x="${f(x)}" y="${f(y + 5.8)}" text-anchor="middle" font-size="16" font-weight="700" fill="${LINE}">${number(l.p)}</text>`; });
    }
    page += `<h3>${says}</h3><svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${s}</svg>`;
  }
  const list = [...used.values()].sort((a, b) => a.id < b.id ? -1 : 1).map((p) => `<div><b>${number(p)}</b>${short(p)}</div>`).join('');
  const html = `<!doctype html><meta charset="utf-8"><style>body{margin:0;width:${W}px;background:${PAPER};color:${INK};font-family:${FONT}}h3{font-size:28px;font-weight:650;margin:0;padding:34px 40px 0}svg{display:block}.list{columns:4;column-gap:22px;padding:22px 40px 40px;font-size:18px;line-height:1.6}.list b{color:${LINE};display:inline-block;width:34px}.list div{break-inside:avoid;padding-left:34px;text-indent:-34px;line-height:1.3;margin-bottom:6px}.list b{text-indent:0}</style>${page}<div class="list">${list}</div>`;
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: W, height: 400 }, deviceScaleFactor: 2 }); await p.setContent(html); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(OUT, 'cut.png'), fullPage: true }); await b.close(); console.log('drawn', 'cut.png');
}

const PICTURES = {
  outside: () => solid('outside', 1500, 860, { from: [0.42, -0.86, 0.72], fov: 22, away: 615, shift: [3, -4, -12], light: [-0.5, 0.35, 1], spread: 0.8, room: 0.42, sun: 2.4, face: 0.62, through: 0.88, floor: true, suns: 10 }),
  apart: () => solid('apart', 1600, 1480, { from: [0.34, -0.86, 0.56], sides: 300, ends: 34, light: [-0.35, -0.5, 1], face: 0.22, through: 1, edges: true, suns: 4, sun: 1.8, room: 0.95 }, { moves: Object.fromEntries(bodies.map((b) => [b.name, moved(b)])), labels: LABELS, over: named }),
  cut,
};
(async () => { for (const n of asked.length ? asked : Object.keys(PICTURES)) await (PICTURES[n] || stop('No picture is called', n))(); })();
