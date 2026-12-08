import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { downloadJson } from "./export";
import { Playback, reducedMotion } from "./playback";
import { readPrefs, writePrefs } from "./prefs";

interface Row { seed: number; beta: number; method: string; outlier: string; auroc: number; rates: number[]; n_points: number; n_outliers: number }

const PREFS_KEY = "event-outliers-bench";
const METHODS: [string, string][] = [["model", "Fitted context Poisson model"], ["len", "LEN (interval length)"], ["rand", "RND (random)"]];
const KINDS: [string, string][] = [["commiss", "Commission"], ["omiss", "Omission"]];
const SVG = "http://www.w3.org/2000/svg";

const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;
const $ = <T extends HTMLElement>(sel: string) => document.querySelector<T>(sel)!;

const fmt = (x: number) => x.toFixed(4);
const signed = (x: number) => (x > 0 ? "+" : x < 0 ? "-" : "") + Math.abs(x).toFixed(4);

function el<K extends keyof HTMLElementTagNameMap>(tag: K, text?: string, cls?: string): HTMLElementTagNameMap[K] {
  const e = document.createElement(tag);
  if (text !== undefined) e.textContent = text;
  if (cls) e.className = cls;
  return e;
}

function svg(tag: string, attrs: Record<string, string | number>, text?: string): SVGElement {
  const e = document.createElementNS(SVG, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, String(v));
  if (text !== undefined) e.textContent = text;
  return e;
}

function find(rows: Row[], seed: number, beta: number, method: string, outlier: string): Row {
  const r = rows.find((x) => x.seed === seed && x.beta === beta && x.method === method && x.outlier === outlier);
  if (!r) throw new Error(`missing row ${seed} ${beta} ${method} ${outlier}`);
  return r;
}

function colors() {
  const cs = getComputedStyle(document.documentElement);
  return { ink: cs.getPropertyValue("--ink").trim(), muted: cs.getPropertyValue("--muted").trim(), line: cs.getPropertyValue("--line").trim(), accent: cs.getPropertyValue("--accent").trim(), ochre: cs.getPropertyValue("--ochre").trim() };
}

/* One axis of omission AUROC; each replicate is a row with a clean tick and a contaminated tick. */
function tickStrip(rows: Row[], seeds: number[], beta: number, highlight: number | null, label: string, W = 640): SVGElement {
  const c = colors();
  const vals = seeds.flatMap((s) => [find(rows, s, 0, "model", "omiss").auroc, find(rows, s, beta, "model", "omiss").auroc]);
  const lo = Math.floor(Math.min(...vals) * 100) / 100;
  const hi = Math.ceil(Math.max(...vals) * 100) / 100;
  const left = W < 640 ? 80 : 96, right = 24, rowH = 32, top = 16;
  const H = top + seeds.length * rowH + 40;
  const x = (v: number) => left + ((v - lo) / (hi - lo)) * (W - left - right);
  const root = svg("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": label });
  for (let t = lo; t <= hi + 1e-9; t += 0.01) {
    root.appendChild(svg("line", { x1: x(t), x2: x(t), y1: top - 4, y2: H - 32, stroke: c.line, "stroke-opacity": 0.35 }));
    root.appendChild(svg("text", { x: x(t), y: H - 12, "text-anchor": "middle", "font-family": "Menlo, monospace", "font-size": 12, fill: c.muted }, t.toFixed(2)));
  }
  seeds.forEach((s, i) => {
    const y = top + i * rowH + rowH / 2;
    const a = find(rows, s, 0, "model", "omiss").auroc;
    const b = find(rows, s, beta, "model", "omiss").auroc;
    const on = highlight === null || highlight === s;
    root.appendChild(svg("text", { x: 0, y: y + 4, "font-family": "Avenir Next, Avenir, sans-serif", "font-size": 13, fill: on ? c.ink : c.muted }, `replicate ${s}`));
    root.appendChild(svg("line", { x1: x(a), x2: x(b), y1: y, y2: y, stroke: c.line, "stroke-width": 1 }));
    root.appendChild(svg("rect", { x: x(a) - 1.5, y: y - 10, width: 3, height: 20, fill: c.accent, opacity: on ? 1 : 0.35 }));
    root.appendChild(svg("rect", { x: x(b) - 1.5, y: y - 10, width: 3, height: 20, fill: c.ochre, opacity: on ? 1 : 0.35 }));
  });
  return root;
}

function render(data: StudyData): void {
  const rows = data.rows as Row[];
  const seeds = data.seeds as number[];
  const betas = (data.betas as number[]).filter((b) => b > 0);
  const state = readPrefs(PREFS_KEY, { seed: seeds[0], beta: 0.3, compare: 0 });
  if (!seeds.includes(state.seed)) state.seed = seeds[0];
  if (!betas.includes(state.beta)) state.beta = 0.3;
  if (state.compare !== 0 && !seeds.includes(state.compare)) state.compare = 0;

  const saved = seeds[0];
  $("#saved-seed").textContent = String(saved);
  const savedClean = find(rows, saved, 0, "model", "omiss").auroc;
  const savedCont = find(rows, saved, 0.3, "model", "omiss").auroc;
  $("#saved-strip").replaceChildren(tickStrip(rows, [saved], 0.3, null, `Replicate ${saved}: clean ${fmt(savedClean)}, beta 0.3 ${fmt(savedCont)}`, 360));
  const list = $("#saved-list");
  list.replaceChildren();
  for (const [k, v] of [["Clean training", fmt(savedClean)], ["Training at beta 0.3", fmt(savedCont)], ["Change", signed(savedCont - savedClean)]]) {
    list.append(el("dt", k), el("dd", v));
  }

  const drawChart = () => {
    const desc = seeds.map((s) => `replicate ${s}: ${fmt(find(rows, s, 0, "model", "omiss").auroc)} to ${fmt(find(rows, s, 0.3, "model", "omiss").auroc)}`).join("; ");
    $("#chart").replaceChildren(tickStrip(rows, seeds, 0.3, state.seed, `Omission AUROC, fitted model, clean then beta 0.3. ${desc}`));
  };

  const seedChips = $("#seed-chips");
  const betaChips = $("#beta-chips");
  const compare = $<HTMLSelectElement>("#compare");
  seedChips.replaceChildren(...seeds.map((s) => { const b = el("button", String(s)); b.type = "button"; b.dataset.seed = String(s); b.setAttribute("aria-label", `Replicate ${s}`); return b; }));
  betaChips.replaceChildren(...betas.map((v) => { const b = el("button", `beta ${v}`); b.type = "button"; b.dataset.beta = String(v); return b; }));
  compare.replaceChildren(el("option", "None"), ...seeds.map((s) => { const o = el("option", `Replicate ${s}`); o.value = String(s); return o; }));
  (compare.options[0] as HTMLOptionElement).value = "0";

  const readings = (seed: number, beta: number) => METHODS.flatMap(([m]) => KINDS.map(([k]) => {
    const clean = find(rows, seed, 0, m, k).auroc;
    const cont = find(rows, seed, beta, m, k).auroc;
    return { replicate: seed, method: m, outlier: k, clean_auroc: clean, contaminated_auroc: cont, change: cont - clean };
  }));

  const update = () => {
    seedChips.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(Number(b.dataset.seed) === state.seed)));
    betaChips.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(Number(b.dataset.beta) === state.beta)));
    compare.value = String(state.compare);
    $("#readings-cap").textContent = `Replicate ${state.seed}, AUROC trained clean and at beta ${state.beta}, same test sequences`;
    const tbody = $("#readings").querySelector("tbody")!;
    tbody.replaceChildren(...readings(state.seed, state.beta).map((r) => {
      const tr = el("tr");
      tr.append(el("td", METHODS.find(([m]) => m === r.method)![1], "label"), el("td", KINDS.find(([k]) => k === r.outlier)![1], "label"), el("td", fmt(r.clean_auroc)), el("td", fmt(r.contaminated_auroc)), el("td", signed(r.change), r.change < 0 ? "down" : undefined));
      return tr;
    }));
    const r0 = find(rows, state.seed, 0, "model", "omiss").rates;
    const r1 = find(rows, state.seed, state.beta, "model", "omiss").rates;
    $("#rates-h").textContent = `Fitted state rates, replicate ${state.seed}`;
    $("#rates").replaceChildren(
      el("dt", "Clean, state 0 / state 1"), el("dd", `${fmt(r0[0])} / ${fmt(r0[1])}`),
      el("dt", `Beta ${state.beta}, state 0 / state 1`), el("dd", `${fmt(r1[0])} / ${fmt(r1[1])}`),
      el("dt", "Ratio state 1 to state 0"), el("dd", `${(r0[1] / r0[0]).toFixed(2)} clean, ${(r1[1] / r1[0]).toFixed(2)} contaminated`),
    );
    const change = (s: number) => find(rows, s, state.beta, "model", "omiss").auroc - find(rows, s, 0, "model", "omiss").auroc;
    $("#result").textContent = state.compare && state.compare !== state.seed
      ? `Beta ${state.beta}: replicate ${state.seed} ${signed(change(state.seed))}, replicate ${state.compare} ${signed(change(state.compare))}`
      : `Beta ${state.beta}: replicate ${state.seed} ${signed(change(state.seed))}. Pick a second replicate to compare.`;
    drawChart();
    writePrefs(PREFS_KEY, state);
  };

  seedChips.addEventListener("click", (e) => { const b = (e.target as HTMLElement).closest("button"); if (b) { state.seed = Number(b.dataset.seed); update(); } });
  betaChips.addEventListener("click", (e) => { const b = (e.target as HTMLElement).closest("button"); if (b) { state.beta = Number(b.dataset.beta); update(); } });
  compare.addEventListener("change", () => { state.compare = Number(compare.value); update(); });

  const playBtn = $<HTMLButtonElement>("#play");
  const pauseBtn = $<HTMLButtonElement>("#pause");
  const playState = $("#playstate");
  const playback = new Playback(seeds.length, 1200, (i) => { state.seed = seeds[i]; update(); }, (s) => {
    playState.textContent = s;
    pauseBtn.disabled = s !== "playing";
  });
  pauseBtn.disabled = true;
  const motionRow = () => { const hide = reducedMotion.matches; playBtn.hidden = hide; pauseBtn.hidden = hide; playState.hidden = hide; };
  motionRow();
  reducedMotion.addEventListener("change", motionRow);
  playBtn.addEventListener("click", () => { if (seeds.indexOf(state.seed) >= seeds.length - 1) playback.jump(0); else playback.jump(seeds.indexOf(state.seed)); playback.play(); });
  pauseBtn.addEventListener("click", () => playback.pause());

  $("#export").addEventListener("click", () => {
    const withSeed = state.compare && state.compare !== state.seed ? state.compare : null;
    const items = readings(state.seed, state.beta).concat(withSeed ? readings(withSeed, state.beta) : []);
    downloadJson(`event-outliers-replicate-${state.seed}-beta-${state.beta}.json`, { setting: "Poisson, Table 1 settings", replicate: state.seed, compare_with: withSeed, beta: state.beta, readings: items }, data, ["C1", "C3", "C5", "C6"]);
  });

  update();
}

async function start(): Promise<void> {
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    const data = await loadData();
    app.hidden = false;
    render(data);
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
  } catch {
    app.hidden = true;
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
