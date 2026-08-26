/* Seafaring Atlas front end — canvas map over the connectivity API. */
"use strict";

const RAMP = [ // sequential blue 100 -> 700 (light -> dark)
  "#cde2fb", "#b7d3f6", "#9ec5f4", "#86b6ef", "#6da7ec", "#5598e7",
  "#3987e5", "#2a78d6", "#256abf", "#1c5cab", "#184f95", "#104281", "#0d366b",
];
const LOG_DECADES = 3; // color span below vmax

const state = {
  mode: "sail", metric: "S", month: 0, thalf: 20, xhalf: 25,
  sel: null,          // selected source segment
  reach: null,        // {values, vmax}
  view: null,         // {edges, vmax}
  path: null,         // {path, legs, score}
  hover: null,
  meta: null,
};

const canvas = document.getElementById("map");
const ctx = canvas.getContext("2d");
const tooltip = document.getElementById("tooltip");
const dark = matchMedia("(prefers-color-scheme: dark)");

// ---------------------------------------------------------------------------
// helpers
// ---------------------------------------------------------------------------

const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
const api = async (path, params) => {
  const u = new URL(path, location.origin);
  for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v);
  const r = await fetch(u);
  return r.json();
};
const qbase = () => ({
  mode: state.mode, metric: state.metric, month: state.month,
  thalf: state.thalf, xhalf: state.xhalf,
});

// value -> [0,1] via log scale under vmax; -> ramp color (anchor flips in dark)
function tOf(v, vmax) {
  if (!(v > 0) || !(vmax > 0)) return null;
  return Math.max(0, Math.min(1, 1 + Math.log10(v / vmax) / LOG_DECADES));
}
function rampColor(t) {
  const n = RAMP.length - 1;
  const i = Math.round((dark.matches ? 1 - t : t) * n);
  return RAMP[i];
}

// projection: equirectangular, fit box to canvas
let proj = null;
function fitProjection() {
  const [x0, x1, y0, y1] = state.meta.bbox;
  const W = canvas.clientWidth, H = canvas.clientHeight, pad = 10;
  const kx = Math.cos((Math.PI / 180) * ((y0 + y1) / 2));
  const sx = (W - 2 * pad) / ((x1 - x0) * kx);
  const sy = (H - 2 * pad) / (y1 - y0);
  const s = Math.min(sx, sy);
  const ox = (W - (x1 - x0) * kx * s) / 2;
  const oy = (H - (y1 - y0) * s) / 2;
  proj = {
    x: (lon) => ox + (lon - x0) * kx * s,
    y: (lat) => H - oy - (lat - y0) * s,
  };
}

// ---------------------------------------------------------------------------
// drawing
// ---------------------------------------------------------------------------

function resize() {
  const dpr = devicePixelRatio || 1;
  canvas.width = canvas.clientWidth * dpr;
  canvas.height = canvas.clientHeight * dpr;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  if (state.meta) { fitProjection(); draw(); }
}

function drawCoast() {
  ctx.fillStyle = css("--land");
  ctx.strokeStyle = css("--baseline");
  ctx.lineWidth = 0.75;
  ctx.beginPath();
  for (const ring of state.meta.coast) {
    ring.forEach(([lo, la], k) => {
      const x = proj.x(lo), y = proj.y(la);
      k ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    });
    ctx.closePath();
  }
  ctx.fill();
  ctx.stroke();
}

function drawEdges() {
  const { edges, vmax } = state.view;
  const segs = state.meta.segments;
  for (let k = edges.length - 1; k >= 0; k--) { // weak first, strong on top
    const [i, j, v] = edges[k];
    const t = tOf(v, vmax);
    if (t === null) continue;
    const x1 = proj.x(segs[i][0]), y1 = proj.y(segs[i][1]);
    const x2 = proj.x(segs[j][0]), y2 = proj.y(segs[j][1]);
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    const dx = x2 - x1, dy = y2 - y1;
    const cx = mx - dy * 0.12, cy = my + dx * 0.12; // slight bow
    ctx.strokeStyle = rampColor(t);
    ctx.globalAlpha = 0.12 + 0.7 * t;
    ctx.lineWidth = 0.7 + 1.6 * t;
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.quadraticCurveTo(cx, cy, x2, y2);
    ctx.stroke();
  }
  ctx.globalAlpha = 1;
}

function drawSegments() {
  const segs = state.meta.segments;
  const reach = state.reach;
  for (let i = 0; i < segs.length; i++) {
    const x = proj.x(segs[i][0]), y = proj.y(segs[i][1]);
    let r = 2.4, fill = css("--muted"), alpha = 0.55;
    if (reach) {
      const t = tOf(reach.values[i], reach.vmax);
      if (t !== null) { r = 3 + 2.5 * t; fill = rampColor(t); alpha = 1; }
      else { r = 1.6; alpha = 0.3; }
    }
    ctx.globalAlpha = alpha;
    ctx.fillStyle = fill;
    ctx.beginPath();
    ctx.arc(x, y, r, 0, 7);
    ctx.fill();
  }
  ctx.globalAlpha = 1;
}

function drawPath() {
  if (!state.path) return;
  const segs = state.meta.segments;
  ctx.strokeStyle = css("--route");
  ctx.lineWidth = 2.5;
  ctx.lineJoin = "round";
  ctx.beginPath();
  state.path.path.forEach((i, k) => {
    const x = proj.x(segs[i][0]), y = proj.y(segs[i][1]);
    k ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
  });
  ctx.stroke();
  ctx.fillStyle = css("--route");
  for (const i of state.path.path) {
    ctx.beginPath();
    ctx.arc(proj.x(segs[i][0]), proj.y(segs[i][1]), 3.5, 0, 7);
    ctx.fill();
  }
}

function drawSel() {
  for (const [i, col] of [[state.hover, css("--ink-2")], [state.sel, css("--ink")]]) {
    if (i === null || i === undefined) continue;
    const s = state.meta.segments[i];
    ctx.strokeStyle = col;
    ctx.lineWidth = 1.75;
    ctx.beginPath();
    ctx.arc(proj.x(s[0]), proj.y(s[1]), 7, 0, 7);
    ctx.stroke();
  }
}

function draw() {
  ctx.fillStyle = css("--surface");
  ctx.fillRect(0, 0, canvas.clientWidth, canvas.clientHeight);
  drawCoast();
  if (!state.reach && state.view) drawEdges();
  drawSegments();
  drawPath();
  drawSel();
  drawLegend();
}

function drawLegend() {
  const rampEl = document.getElementById("legend-ramp");
  const g = rampEl.getContext("2d");
  for (let x = 0; x < 120; x++) {
    g.fillStyle = rampColor(x / 119);
    g.fillRect(x, 0, 1, 8);
  }
  const vmax = state.reach ? state.reach.vmax : state.view ? state.view.vmax : 0;
  document.getElementById("legend-title").textContent =
    (state.reach ? "reachability " : "edge ") +
    (state.metric === "S" ? "S (risk-adj.)" : "P") + " — log scale";
  document.getElementById("legend-lo").textContent =
    vmax > 0 ? "≤" + (vmax / 10 ** LOG_DECADES).toExponential(0) : "";
  document.getElementById("legend-hi").textContent = vmax > 0 ? vmax.toPrecision(2) : "";
}

// ---------------------------------------------------------------------------
// data + interaction
// ---------------------------------------------------------------------------

async function refresh() {
  const meta = state.meta;
  // drift npz may lack Xmax -> disable S
  const hasX = meta.modes[state.mode].has_x;
  document.querySelector('#metric-ctl [data-v="S"]').disabled = !hasX;
  if (!hasX && state.metric === "S") setMetric("P");
  document.getElementById("halves").style.display =
    state.metric === "S" ? "" : "none";

  state.view = await api("/api/view", qbase());
  if (state.sel !== null) {
    state.reach = await api("/api/reach", { ...qbase(), seg: state.sel });
    if (state.path) {
      state.path = await api("/api/path",
        { ...qbase(), src: state.sel, dst: state.path.path.at(-1) });
      renderLegs();
    }
  }
  draw();
}

function nearestSeg(px, py) {
  let best = null, bd = 12 * 12; // 12px hit radius
  state.meta.segments.forEach(([lo, la], i) => {
    const dx = proj.x(lo) - px, dy = proj.y(la) - py;
    const d = dx * dx + dy * dy;
    if (d < bd) { bd = d; best = i; }
  });
  return best;
}

function renderLegs() {
  const route = document.getElementById("route");
  const hint = document.getElementById("hint");
  if (!state.path) { route.hidden = true; hint.hidden = false; return; }
  route.hidden = false; hint.hidden = true;
  document.getElementById("route-title").textContent =
    `Route — ${state.path.legs.length} legs, bottleneck ${state.path.score.toPrecision(3)}`;
  const tb = document.querySelector("#legs tbody");
  tb.innerHTML = "";
  const segs = state.meta.segments;
  for (const l of state.path.legs) {
    const tr = document.createElement("tr");
    const name = (i) => `${segs[i][0].toFixed(1)},${segs[i][1].toFixed(1)}`;
    tr.innerHTML =
      `<td>${name(l.from)} → ${name(l.to)}</td><td>${l.month ?? "—"}</td>` +
      `<td>${l.P}</td><td>${l.T_days ?? "—"}</td><td>${l.Xmax_km ?? "—"}</td>`;
    tb.appendChild(tr);
  }
}

function showTooltip(i, px, py) {
  const [lo, la] = state.meta.segments[i];
  let html = `<strong>seg ${i}</strong> &nbsp;${lo.toFixed(2)}, ${la.toFixed(2)}`;
  if (state.reach) {
    const v = state.reach.values[i];
    html += `<br><span class="tt-val">${state.metric} = ${v > 0 ? v.toExponential(2) : 0}</span>`;
  }
  tooltip.innerHTML = html;
  tooltip.hidden = false;
  const wrap = canvas.parentElement.getBoundingClientRect();
  tooltip.style.left = Math.min(px + 14, wrap.width - 230) + "px";
  tooltip.style.top = (py + 14) + "px";
}

canvas.addEventListener("pointermove", (e) => {
  if (!state.meta) return;
  const r = canvas.getBoundingClientRect();
  const i = nearestSeg(e.clientX - r.left, e.clientY - r.top);
  if (i !== state.hover) { state.hover = i; draw(); }
  if (i !== null) showTooltip(i, e.clientX - r.left, e.clientY - r.top);
  else tooltip.hidden = true;
});
canvas.addEventListener("pointerleave", () => {
  state.hover = null; tooltip.hidden = true; draw();
});

canvas.addEventListener("click", async (e) => {
  if (!state.meta) return;
  const r = canvas.getBoundingClientRect();
  const i = nearestSeg(e.clientX - r.left, e.clientY - r.top);
  if (i === null) { clearSel(); return; }
  if (state.sel === null || i === state.sel) {
    state.sel = i;
    state.path = null;
    state.reach = await api("/api/reach", { ...qbase(), seg: i });
  } else {
    state.path = await api("/api/path", { ...qbase(), src: state.sel, dst: i });
  }
  document.getElementById("clear").hidden = false;
  renderLegs();
  draw();
});

function clearSel() {
  state.sel = null; state.reach = null; state.path = null;
  document.getElementById("clear").hidden = true;
  renderLegs();
  draw();
}
document.getElementById("clear").addEventListener("click", clearSel);

// controls
function segCtl(id, apply) {
  const el = document.getElementById(id);
  el.addEventListener("click", (e) => {
    const b = e.target.closest("button[data-v]");
    if (!b || b.disabled) return;
    el.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b));
    apply(b.dataset.v);
    refresh();
  });
}
function setMetric(v) {
  state.metric = v;
  document.querySelectorAll("#metric-ctl button").forEach(
    (x) => x.classList.toggle("on", x.dataset.v === v));
}
segCtl("mode-ctl", (v) => { state.mode = v; });
segCtl("metric-ctl", (v) => { state.metric = v; });

const monthEl = document.getElementById("month");
monthEl.addEventListener("input", () => {
  state.month = +monthEl.value;
  document.getElementById("month-label").textContent =
    state.month === 0 ? "Best" : state.meta.months[state.month - 1];
  refresh();
});
for (const id of ["thalf", "xhalf"]) {
  document.getElementById(id).addEventListener("change", (e) => {
    state[id] = +e.target.value || state[id];
    refresh();
  });
}

dark.addEventListener("change", draw);
addEventListener("resize", resize);

(async function init() {
  state.meta = await api("/api/meta", {});
  document.querySelectorAll("#mode-ctl button").forEach((b) => {
    b.disabled = !(b.dataset.v in state.meta.modes);
    b.title = b.disabled ? "no connectivity file yet" : "";
  });
  resize();
  await refresh();
})();
