/*
 * Test page of the dashboard cards: simulates the parts of Home Assistant the cards use.
 *
 * All values are invented, except in the scenario nano4. Without options the page shows the cards; with ?check it goes
 * through all states, widths and languages and reports what is wrong to the server.
 * Options: scenario, lang, theme, width and card (comma-separated), silo, bare (no menus).
 */

const CARDS = ["system", "boiler", "storage", "circuits", "pellets"];
const WIDTHS = [320, 344, 360, 400, 480, 619, 620, 760, 1100];
const DAY = 86400000;

const load = (url) => fetch(url).then((response) => response.json());
const [model, de, en] = await Promise.all(["/model.json", "/names/de.json", "/names/en.json"].map(load));
const NAMES = { de, en };

// ---------------------------------------------------------------------------
// Simulated Home Assistant
// ---------------------------------------------------------------------------

/** An invented plant: buffer with three probes, hot water and two heating circuits. */
const PLANT = {
  state: "full_firing", error_number: "no_fault", error_status: "off", output: 84, o2: 7.4, draft_fan: 61,
  boiler_temp: 71.3, boiler_setpoint: 72, return_temp: 58.6, flue_temp: 142.5, combustion_temp: 108.2,
  outdoor_temp: -3.4, outdoor_temp_avg: -1.2,
  buffer_temp_top: 68.4, buffer_temp_mid: 55.1, buffer_temp_bot: 37.9, buffer_fill: 64, buffer_setpoint: 65, buffer_pump: "on",
  dhw_temp: 52.6, dhw_pump: "off",
  pellet_silo: 3250, pellet_consumption_total: 18430, pellet_energy_total: 88464,
  flow_temp: 41.2, flow_setpoint: 42, hc1_room_temp: 21.4, hc1_room_setpoint: 21, hk1_pump: "on",
  hc2_flow_temp: 33.7, hc2_flow_setpoint: 34, hc2_pump: "on",
};
const OFF = {
  state: "off", output: 0, o2: 21, draft_fan: 0, boiler_temp: 34.8, boiler_setpoint: 0, return_temp: 32.1,
  flue_temp: 31.2, combustion_temp: 33.5, buffer_pump: "off",
};
const circuit = (name, flow, pump) => ({
  [`hc${name}_flow_temp`]: flow,
  [`hc${name}_flow_setpoint`]: flow === null ? null : flow + 1,
  [`hc${name}_pump`]: pump,
});
const without = (pattern) => Object.fromEntries(Object.keys(PLANT).filter((key) => pattern.test(key)).map((key) => [key, undefined]));
const all = (value) => Object.fromEntries(Object.keys(PLANT).map((key) => [key, value]));

/** Changes to the plant: undefined removes an entity, null makes its state unknown. */
const SCENARIOS = {
  full_firing: {},
  off: OFF,
  start_preparation: { ...OFF, state: "start_preparation", boiler_setpoint: 72 },
  boiler_start: { ...OFF, state: "boiler_start", boiler_setpoint: 72, draft_fan: 40 },
  ignition_monitoring: { ...OFF, state: "ignition_monitoring", boiler_setpoint: 72 },
  ignition: { ...OFF, state: "ignition", boiler_setpoint: 72, output: 30, dhw_pump: "on" },
  transition: { state: "transition_full_firing", output: 55, boiler_temp: 58.2 },
  embers: { ...OFF, state: "ember_preservation" },
  waiting_ash_removal: { ...OFF, state: "waiting_ash_removal", boiler_temp: 61.9 },
  ash_removal: { ...OFF, state: "ash_removal" },
  cleaning: { ...OFF, state: "cleaning" },
  ignition_test: { ...OFF, state: "ignition_test", boiler_setpoint: 72 },
  burnout: { ...OFF, state: "burnout" },
  safety_limiter: { ...OFF, state: "safety_limiter" },
  manual: { ...OFF, state: "manual" },
  log_wood: { state: "log_wood", output: 40 },
  fault: { ...OFF, error_status: "on", error_number: { de: "Verbrennungsstörung", en: "Combustion fault" }, code: 29 },
  fault_without_code: { ...OFF, error_status: "on", error_number: null },
  fault_status_unknown: { error_status: null, error_number: null },
  unavailable: all("unavailable"),
  unknown: all(null),
  unknown_state_code: { state: null, stateCode: 99 },
  some_unknown: { output: null, outdoor_temp: null, buffer_temp_mid: null, hk1_pump: null, hc2_flow_temp: null, pellet_silo: null, dhw_pump: null },
  no_state_entity: { state: undefined, error_status: undefined, error_number: undefined },
  minimal: { ...without(/./), state: "full_firing", boiler_temp: 70.1 },
  no_buffer: { ...without(/^buffer_(temp|fill|setpoint)/), hc2_pump: "off" },
  no_hot_water: without(/^dhw/),
  no_circuits: without(/^h[ck]|^flow/),
  no_silo: without(/^pellet_silo/),
  no_pellets: without(/^pellet/),
  no_storage: without(/^buffer|^dhw/),
  two_probes: { buffer_temp_mid: undefined, buffer_fill: undefined, outdoor_temp_avg: undefined, buffer_setpoint: undefined },
  all_circuits: {
    ...circuit("a", 60.2, "on"), ...circuit("3", 28.8, "off"), ...circuit("4", null, null),
    ...circuit("5", 45.5, "on"), ...circuit("6", 38, "off"), ...circuit("b", 55.5, "on"),
  },
  all_tanks: {
    dhwa_temp: 48.8, dhwa_pump: "on", dhw2_temp: 42.5, dhw2_pump: "off", dhw3_temp: 47.4, dhw3_pump: "on",
    dhwb_temp: null, dhwb_pump: null,
  },
  other_tank: { ...without(/^dhw/), dhw2_temp: 42.5, dhw2_pump: "on" },
  four_circuits: { ...circuit("3", 28.8, "off"), ...circuit("4", 35.1, "on") },
  wide_values: {
    outdoor_temp: -21.8, output: 100, flue_temp: 1188.8, boiler_temp: 100.5, o2: 20.9,
    pellet_silo: 12850, pellet_consumption_total: 1234567, pellet_energy_total: 5925921,
  },
  low_stock: { pellet_silo: 310 },
  no_statistics: { statistics: false },
  fahrenheit: { fahrenheit: true },
  // The Nano.4 of issue #4: the entities that are enabled for it, with the values it sent.
  nano4: {
    ...without(/./),
    state: "off", error_number: "no_fault", output: 0, o2: 20.9, boiler_temp: 71.5, boiler_setpoint: 0,
    return_temp: 69.3, flue_temp: 81.6, combustion_temp: 113.0, outdoor_temp: 8.8, buffer_temp_top: 70.0,
    buffer_temp_mid: 69.4, buffer_temp_bot: 66.9, buffer_fill: 100, dhw2_temp: 42.5, dhw3_temp: 47.4,
    pellet_silo: 4325, pellet_consumption_total: 7072, hc3_flow_temp: 44.8, hc3_flow_setpoint: 45,
    hc5_flow_temp: 33.6, hc5_flow_setpoint: 0, error_status: "off", buffer_pump: "off", dhw2_pump: "off",
    dhw3_pump: "off", hc3_pump: "on", hc5_pump: "off", pellet_energy_total: 33946,
  },
};

const BOILER = "b01";
const UNITS = { temperature: "°C", percent: "%", weight: "kg", weight_total: "kg", energy: "kWh" };

function makeHass({ scenario = "full_firing", lang = "de", dark = false, changes = {}, prefix = "heating" } = {}) {
  const values = { ...PLANT, ...SCENARIOS[scenario], ...changes };
  const now = Date.now();
  const entities = {};
  const states = {};
  const registry = {};
  for (const platform of ["sensor", "binary_sensor"]) {
    for (const { key, kind, translation_key: translationKey, circuit: name } of model[platform]) {
      let value = values[key];
      if (value === undefined) continue;
      value = value?.[lang] ?? value;
      const id = `${platform}.${prefix}_${key}`;
      const label = NAMES[lang].entity[platform][translationKey].name.replace("{circuit}", name);
      let unit = UNITS[kind];
      if (values.fahrenheit && unit === "°C" && typeof value === "number") [value, unit] = [value * 1.8 + 32, "°F"];
      const attributes = { friendly_name: `Hargassner ${label}`, ...(unit && { unit_of_measurement: unit }) };
      if (key === "error_number" && value) attributes.code = value === "no_fault" ? 0 : values.code;
      if (key === "error_status" && value) {
        Object.assign(attributes, { code: values.code ?? 0, description: values.error_number?.[lang] ?? null });
      }
      if (key === "state" && values.stateCode) attributes.code = values.stateCode;
      const time = new Date(now - (key === "state" ? 95 : 1) * 60000).toISOString();
      entities[id] = { entity_id: id, name: label, platform: "hargassner_nano", device_id: BOILER, translation_key: translationKey };
      states[id] = { entity_id: id, state: value === null ? "unknown" : String(value), attributes, last_changed: time, last_updated: time };
      registry[id] = { entity_id: id, config_entry_id: "entry", unique_id: `entry_${key}` };
    }
  }
  const callWS = async (message) => {
    if (message.type === "config/entity_registry/get_entries") {
      return Object.fromEntries(message.entity_ids.map((id) => [id, registry[id]]));
    }
    if (message.type !== "recorder/statistics_during_period") throw new Error(`Unexpected call ${message.type}`);
    if (values.statistics === false) return {};
    const [id] = message.statistic_ids;
    if (message.period === "month") return { [id]: [{ start: now - 60 * DAY, max: 5000 }, { start: now - 30 * DAY, max: 4100 }] };
    const midnight = new Date(now).setHours(0, 0, 0, 0);
    const used = [31, 38, 42, 35, 44, 51, 47, 36, 19];
    const total = Number(states[id].state) || 0;
    return { [id]: used.map((change, i) => ({ start: midnight - (8 - i) * DAY, change, state: total - 3 })) };
  };
  const formatEntityState = ({ entity_id: id, state, attributes }) => {
    if (id.endsWith("_state")) return NAMES[lang].entity.sensor.state.state[state] ?? state;
    const unit = attributes.unit_of_measurement;
    if (!unit) return state;
    const digits = unit.startsWith("°") ? 1 : 0;
    const format = new Intl.NumberFormat(lang === "de" ? "de-DE" : "en-US", {
      minimumFractionDigits: digits,
      maximumFractionDigits: unit === "%" ? 1 : digits,
    });
    return `${format.format(state)}${unit === "%" && lang === "en" ? "" : "\u00a0"}${unit}`;
  };
  return {
    entities,
    states,
    callWS,
    formatEntityState,
    devices: { [BOILER]: { id: BOILER, name: "Hargassner" } },
    language: lang,
    locale: { language: lang, time_format: "language" },
    themes: { darkMode: dark },
    config: { time_zone: Intl.DateTimeFormat().resolvedOptions().timeZone },
  };
}

customElements.define(
  "ha-card",
  class extends HTMLElement {
    constructor() {
      super();
      const style = ":host{display:block;border:1px solid var(--divider-color);border-radius:12px;background:var(--card-background-color)}";
      this.attachShadow({ mode: "open" }).innerHTML = `<style>${style}</style><slot></slot>`;
    }
  },
);

// ---------------------------------------------------------------------------
// Checks
// ---------------------------------------------------------------------------

const options = new URLSearchParams(location.search);
const problems = new Map();
let current = "";

/** Collects a problem once, with the first place it appeared and how often. */
function report(text) {
  const entry = problems.get(text) || { text, first: current, count: 0 };
  entry.count += 1;
  problems.set(text, entry);
}
const expect = (condition, text) => condition || report(text);

if (options.has("check")) {
  window.addEventListener("error", (ev) => report(`error: ${ev.message}`));
  window.addEventListener("unhandledrejection", (ev) => report(`unhandled rejection: ${ev.reason?.stack || ev.reason}`));
  for (const level of ["error", "warn", "debug"]) {
    console[level] = (...args) => report(`console.${level}: ${args.map((arg) => arg?.stack || arg).join(" ")}`);
  }
}

await import("/cards/hargassner-nano.js?v=test-1");

const main = document.querySelector("main");

/** A card in a box of the given width. */
function mount(type, hass, width, config = {}) {
  const box = document.createElement("div");
  box.style.width = `${width}px`;
  const card = document.createElement(`hargassner-${type}-card`);
  card.setConfig({ type: `custom:hargassner-${type}-card`, ...config });
  card.hass = hass;
  box.append(card);
  main.append(box);
  return card;
}

/** Until the registry, the statistics and the resize observer have done their part. */
async function settled() {
  for (let i = 0; i < 4; i++) await new Promise((resolve) => requestAnimationFrame(() => setTimeout(resolve)));
}

const rootOf = (card) => card.shadowRoot.querySelector(".root");
const visible = (text) => text.replaceAll("\u00ad", "").replace(/\s+/g, " ").trim();
const textOf = (card) => visible(rootOf(card).textContent);

/** Texts with the drawn part that has to contain them. */
const CONTAINERS = [
  [".display-text", ".display"],
  [".cabinet-text", ".cabinet"],
  [".tank-number, .tank-name, .tank-missing", ".tank-edge"],
  [".ring text", ".track"],
];

function checkLayout(card) {
  const outer = card.shadowRoot.querySelector("ha-card").getBoundingClientRect();
  const boxes = [];
  const walker = document.createTreeWalker(rootOf(card), NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const text = visible(walker.currentNode.data);
    if (!text) continue;
    const parent = walker.currentNode.parentElement;
    const range = document.createRange();
    range.selectNodeContents(walker.currentNode);
    const svg = parent.closest("svg");
    for (const rect of svg ? [parent.getBoundingClientRect()] : range.getClientRects()) {
      if (rect.width) boxes.push({ text, rect });
    }
    // Long words may only be divided where they have a soft hyphen.
    if (!svg) {
      for (const { index, 0: word } of walker.currentNode.data.matchAll(/[^\s\u00ad-]+/g)) {
        const top = (at) => {
          range.setStart(walker.currentNode, at);
          range.setEnd(walker.currentNode, at + 1);
          return [...range.getClientRects()].at(-1)?.top;
        };
        if (top(index) !== top(index + word.length - 1)) report(`broken word: "${word}" in "${text}"`);
      }
    }
    const size = parseFloat(getComputedStyle(parent).fontSize) * (svg ? parent.getScreenCTM().a : 1);
    if (size < 10.4) report(`smaller than 10.4 px: "${text}" (${size.toFixed(1)})`);
  }
  for (const { text, rect } of boxes) {
    if (rect.left < outer.left + 3 || rect.right > outer.right - 3 || rect.top < outer.top || rect.bottom > outer.bottom) {
      report(`outside the card: "${text}"`);
    }
  }
  // Texts must not overlap. Line boxes are higher than the letters, so allow a little.
  for (let i = 0; i < boxes.length; i++) {
    for (let j = i + 1; j < boxes.length; j++) {
      const [a, b] = [boxes[i].rect, boxes[j].rect];
      const x = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const y = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (x > 1 && y > 5) report(`overlap: "${boxes[i].text}" and "${boxes[j].text}"`);
    }
  }
  for (const [inner, container] of CONTAINERS) {
    for (const text of rootOf(card).querySelectorAll(inner)) {
      let group = text.parentElement;
      while (group && !group.querySelector(container)) group = group.parentElement;
      const limit = group?.querySelector(container).getBoundingClientRect();
      const rect = text.getBoundingClientRect();
      if (limit && (rect.left < limit.left + 1 || rect.right > limit.right - 1)) report(`wider than ${container}: "${visible(text.textContent)}"`);
    }
  }
  for (const element of rootOf(card).querySelectorAll("div, section, li, b, h3, small")) {
    if (element.clientWidth && element.scrollWidth > element.clientWidth + 1) {
      report(`overflow in .${element.className}: "${visible(element.textContent).slice(0, 60)}"`);
    }
  }
}

const WRONG = /undefined|NaN|\bnull\b|Infinity|Invalid|\[object|\{\w+\}/;
// Nothing of this may be claimed or drawn while the values are missing.
const CLAIMS = /Keine Störung|No fault|Pumpe aus|Pump off|Pumpe läuft|Pump on|lädt nicht|not charging|wird geladen|kein Sollwert|no target|\b0\s?%|\b0 kg/;
const MOVEMENT = ".flow.on, .feed.on, .heat.on, .wave, .flame, .sparks, .falling.on, .smoke.on";

function checkText(card, scenario) {
  const leftover = WRONG.exec(rootOf(card).innerHTML);
  if (leftover) report(`leftover in the text or markup: ${leftover[0]}`);
  if (!["unavailable", "unknown"].includes(scenario)) return;
  const claim = CLAIMS.exec(textOf(card));
  if (claim) report(`claims "${claim[0]}" without a value`);
  if (rootOf(card).querySelector(MOVEMENT)) report("something moves without a value");
}

/** Every card in every state, width and language; the theme changes colours only. */
async function checkAll() {
  for (const scenario of Object.keys(SCENARIOS)) {
    const config = scenario === "off" ? { silo_capacity: 6000 } : {};
    for (const lang of ["de", "en"]) {
      // The cards keep statistics for a while; an own prefix keeps the states apart.
      const hass = makeHass({ scenario, lang, dark: lang === "en", prefix: scenario });
      const cards = CARDS.flatMap((type) => WIDTHS.map((width) => [`${type}, ${width} px, ${scenario}, ${lang}`, mount(type, hass, width, config)]));
      await settled();
      for (const [place, card] of cards) {
        current = place;
        checkLayout(card);
        checkText(card, scenario);
      }
      main.replaceChildren();
    }
  }
}

async function checkBehaviour() {
  const query = (card, selector) => rootOf(card).querySelector(selector);
  const system = mount("system", makeHass(), 400);
  await settled();
  const flame = query(system, ".flame");
  const flow = query(system, ".flow.on");
  expect(flame && flow, "no fire or flow while heating");
  expect(flame && getComputedStyle(flame).animationName === "hg-flame", "the flame does not move");
  system.hass = makeHass({ changes: { boiler_temp: 72.9, output: 100 } });
  await settled();
  expect(query(system, ".flame") === flame && query(system, ".flow.on") === flow, "a new value restarts the animations");
  expect(textOf(system).includes("72,9"), "a new value is not shown");
  system.hass = makeHass({ scenario: "off" });
  await settled();
  expect(!query(system, ".flame"), "fire while the boiler is off");
  expect(!query(system, ".feed.on"), "pellets move while the boiler is off");

  let asked = null;
  document.addEventListener("hass-more-info", (ev) => (asked = ev.detail.entityId));
  query(system, ".display").dispatchEvent(new MouseEvent("click", { bubbles: true, composed: true }));
  expect(asked === "sensor.heating_boiler_temp", `a click opens ${asked}`);
  query(system, ".pill").dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", bubbles: true, composed: true }));
  expect(asked === "binary_sensor.heating_error_status", `the Enter key opens ${asked}`);

  const fault = mount("system", makeHass({ scenario: "fault" }), 400);
  const other = mount("boiler", makeHass(), 400, { device_id: "gone" });
  const empty = mount("pellets", { ...makeHass(), entities: {} }, 400);
  const statistics = mount("pellets", makeHass(), 400);
  await settled();
  expect(/Störung 29.*Verbrennungsstörung/.test(textOf(fault)), "the fault is not shown");
  expect(query(fault, ".boiler.fault"), "the boiler does not show the fault");
  expect(textOf(other).includes("Keine Heizung gefunden"), "a card shows another boiler than chosen");
  expect(textOf(empty).includes("Keine Heizung gefunden"), "no message without a boiler");
  // 7 full days: 38 + 42 + 35 + 44 + 51 + 47 + 36 = 293 kg; 3250 kg / 41.9 kg = 78 days
  for (const text of ["Ø pro Tag42 kg", "Reicht noch etwa78 Tage", "65 % des höchsten aufgezeichneten Stands", "Heute22"]) {
    expect(textOf(statistics).replaceAll("\u00a0", " ").includes(text), `"${text}" is missing: ${textOf(statistics)}`);
  }
  main.replaceChildren();

  let refused = false;
  try {
    document.createElement("hargassner-pellets-card").setConfig({ silo_capacity: "full" });
  } catch {
    refused = true;
  }
  expect(refused, "a wrong silo capacity is accepted");
}

/** Without access to the registry the circuits are recognised by their names. */
async function checkRefused() {
  const hass = makeHass({ scenario: "all_circuits" });
  for (const entity of Object.values(hass.entities)) entity.device_id = "b02";
  hass.callWS = () => Promise.reject(new Error("refused"));
  const guessed = mount("circuits", hass, 400);
  const pellets = mount("pellets", { ...makeHass({ prefix: "refused" }), callWS: hass.callWS }, 400);
  await settled();
  expect(rootOf(guessed).querySelectorAll("section").length === 8, "circuits are not recognised by their names");
  expect(textOf(guessed).includes("28,8"), "values of a guessed circuit are missing");
  expect(textOf(pellets).includes("liefert gerade keine Statistik"), `no message without statistics: ${textOf(pellets)}`);
  main.replaceChildren();
  // The card mentions this on the console, at the level for debugging.
  for (const text of problems.keys()) if (text.startsWith("console.debug") && text.includes("refused")) problems.delete(text);
}

/** Every hot water tank is shown, also if tank 1 is missing or the registry cannot be read. */
async function checkTanks() {
  current = "checkTanks";
  // Own devices: the cards remember the entities of a device.
  const plant = (scenario, device) => {
    const hass = makeHass({ scenario, prefix: device });
    for (const entity of Object.values(hass.entities)) entity.device_id = device;
    return hass;
  };
  const one = mount("storage", plant("other_tank", "t1"), 400);
  const both = plant("nano4", "t2");
  const nano4 = ["system", "storage"].map((type) => mount(type, both, 400));
  const circuits = mount("circuits", both, 400);
  const all = mount("system", plant("all_tanks", "t3"), 760);
  const refused = { ...plant("all_tanks", "t4"), callWS: () => Promise.reject(new Error("refused")) };
  const guessed = mount("storage", refused, 760);
  await settled();
  expect(textOf(one).includes("42,5") && !textOf(one).includes("Boiler 2"), `single tank: ${textOf(one)}`);
  for (const card of nano4) {
    for (const text of ["Boiler 2", "42,5", "Boiler 3", "47,4"]) expect(textOf(card).includes(text), `"${text}" is missing: ${textOf(card)}`);
    expect(!textOf(card).includes("Boiler 1"), "tank 1 is shown but not installed");
  }
  for (const card of [nano4[0], circuits]) {
    for (const text of ["Heizkreis 3", "Heizkreis 5"]) expect(textOf(card).includes(text), `"${text}" is missing: ${textOf(card)}`);
    expect(!textOf(card).includes("Heizkreis 1"), "circuit 1 is shown but not installed");
  }
  expect(textOf(all).includes("+2 Warmwasser"), "tanks that are not drawn are not mentioned");
  expect(rootOf(guessed).querySelectorAll("section").length === 6, "tanks are not recognised by their names");
  main.replaceChildren();
  for (const text of problems.keys()) if (text.startsWith("console.debug") && text.includes("refused")) problems.delete(text);
}

async function checkStrategy() {
  const strategy = customElements.get("ll-strategy-dashboard-hargassner-dashboard");
  const native = new Set(["history-graph", "statistics-graph", "entities"]);
  for (const scenario of Object.keys(SCENARIOS)) {
    current = `checkStrategy, ${scenario}`;
    const hass = makeHass({ scenario });
    const { views } = await strategy.generate({ silo_capacity: 6000 }, hass);
    expect(views.length === 2, `${views.length} views`);
    const listed = new Set();
    for (const card of views.flatMap((view) => view.sections.flatMap((section) => section.cards))) {
      expect(native.has(card.type) || customElements.get(card.type.replace("custom:", "")), `unknown card ${card.type}`);
      for (const { entity, name } of card.entities || []) {
        expect(hass.states[entity], `unknown entity ${entity}`);
        expect(name && !name.startsWith("Hargassner"), `name of ${entity}: ${name}`);
        if (card.type === "entities") listed.add(entity);
      }
    }
    const count = Object.keys(hass.entities).length;
    expect(listed.size === count, `${listed.size} of ${count} entities listed`);
    expect(!WRONG.test(JSON.stringify(views)), "leftover in the views");
  }
  current = "checkStrategy";
  const none = await strategy.generate({}, { ...makeHass(), entities: {} });
  expect(none.views[0].cards[0].type === "markdown", "no message without a boiler");
  expect(strategy.getCreateSuggestions(makeHass()).title === "Heizung", "no suggested name");
  expect(window.customStrategies.some((item) => item.type === "hargassner-dashboard" && item.strategyType === "dashboard"), "dashboard not announced");
  expect(window.customCards.length === CARDS.length, `${window.customCards.length} cards announced`);
  const boilerCard = window.customCards.find((card) => card.type === "hargassner-boiler-card");
  expect(boilerCard.getEntitySuggestion(makeHass(), "sensor.heating_flue_temp")?.config.device_id === BOILER, "card not suggested for its entity");
  expect(boilerCard.getEntitySuggestion(makeHass(), "sensor.heating_dhw_temp") === null, "card suggested for an entity it does not show");
}

/** Home Assistant replaces the registry when it starts; the cards have to be in the new one too. */
async function checkRegistry() {
  const native = window.customElements;
  const replaced = new Map();
  const replacement = { get: (name) => replaced.get(name), define: (name, element) => replaced.set(name, element) };
  Object.defineProperty(window, "customElements", { value: replacement, configurable: true });
  native.define("home-assistant", class extends HTMLElement {});
  await settled();
  Object.defineProperty(window, "customElements", { value: native, configurable: true });
  expect(replaced.size === CARDS.length + 2, `${replaced.size} elements in the registry of Home Assistant`);
}

async function checkEditor() {
  for (const name of CARDS) {
    const type = `custom:hargassner-${name}-card`;
    const element = customElements.get(`hargassner-${name}-card`);
    expect(element.getStubConfig(makeHass()).device_id === BOILER, `${name}: no boiler suggested`);
    const editor = element.getConfigElement();
    editor.setConfig({ type, silo_capacity: 5000 });
    editor.hass = makeHass();
    const form = editor.querySelector("ha-form");
    for (const field of form.schema) expect(form.computeLabel(field) !== field.name, `no label for ${field.name}`);
    let changed = null;
    editor.addEventListener("config-changed", (ev) => (changed = JSON.stringify(ev.detail.config)));
    form.dispatchEvent(new CustomEvent("value-changed", { detail: { value: { device_id: "b07", silo_capacity: undefined } } }));
    expect(changed === JSON.stringify({ type, device_id: "b07" }), `${name}: the editor sends ${changed}`);
  }
}

// ---------------------------------------------------------------------------
// Page
// ---------------------------------------------------------------------------

async function runChecks() {
  await Promise.all([400, 500, 700].map((weight) => document.fonts.load(`${weight} 14px Roboto`)));
  const canvas = document.createElement("canvas").getContext("2d");
  const measure = (font) => ((canvas.font = `14px ${font}`), canvas.measureText("Heizkreis 1 Rücklauf").width);
  expect(measure("Roboto, monospace") !== measure("monospace"), "the font Roboto is missing, so widths cannot be checked");
  for (const check of [checkRegistry, checkBehaviour, checkRefused, checkTanks, checkStrategy, checkEditor, checkAll]) {
    current = check.name;
    await check().catch((err) => report(`${check.name} failed: ${err.stack}`));
  }
  const cards = Object.keys(SCENARIOS).length * CARDS.length * WIDTHS.length * 2;
  await fetch("/result", { method: "POST", body: JSON.stringify({ cards, problems: [...problems.values()] }) });
}

function showMenus(choice) {
  const menus = { scenario: Object.keys(SCENARIOS), lang: ["de", "en"], theme: ["light", "dark"] };
  for (const [name, values] of Object.entries(menus)) {
    const select = document.createElement("select");
    select.setAttribute("aria-label", name);
    select.append(...values.map((value) => new Option(value, value, false, value === choice[name])));
    select.addEventListener("change", () => {
      options.set(name, select.value);
      location.search = options;
    });
    document.querySelector("nav").append(select);
  }
}

function showCards() {
  const choice = {
    scenario: options.get("scenario") || "full_firing",
    lang: options.get("lang") || "de",
    theme: options.get("theme") || "light",
  };
  if (options.has("bare")) document.querySelector("nav").remove();
  else showMenus(choice);
  const dark = choice.theme === "dark";
  document.documentElement.classList.toggle("dark", dark);
  const config = options.has("silo") ? { silo_capacity: Number(options.get("silo")) } : {};
  for (const width of (options.get("width") || "400").split(",")) {
    for (const type of (options.get("card") || CARDS.join()).split(",")) mount(type, makeHass({ ...choice, dark }), Number(width), config);
  }
}

if (options.has("check")) await runChecks();
else showCards();
