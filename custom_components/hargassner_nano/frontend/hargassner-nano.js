/*
 * Hargassner Nano - animated dashboard cards and a dashboard strategy for Home Assistant.
 *
 * Community project, not affiliated with or endorsed by Hargassner. All drawings are made
 * for this project. The cards only read; the integration cannot change anything on the boiler.
 *
 * The cards find the entities of a boiler through the entity registry, so renamed entities
 * keep working. Parts of the heating system without entities are not drawn, and a value
 * that is not available is shown as unknown, never as "off" or "fine".
 */

const DOMAIN = "hargassner_nano";
const DOCS_URL = "https://github.com/VierNeunStein/hargassner_nano";
// The integration loads this file with its own version in the address (?v=...).
const VERSION = (new URL(import.meta.url).searchParams.get("v") || "dev").split("-")[0];

const STRINGS = {
  en: {
    system: "Heating system",
    boiler: "Boiler",
    storage: "Buffer & hot water",
    storage_buffer: "Buffer tank",
    storage_dhw: "Hot water",
    circuits: "Heating circuits",
    pellets: "Pellets",
    details: "All entities",
    temperatures: "Temperatures",
    operation: "Operation",
    other: "Other",
    unknown: "unknown",
    unavailable: "not available",
    unknown_state: "Unknown state",
    unknown_state_code: "Unknown state (no. {code})",
    no_state: "Boiler state not available",
    since: "since {time}",
    changed: "Last time a value changed",
    offline: "Not reachable",
    offline_text: "No connection to the boiler. All values are unknown at the moment.",
    no_boiler: "No boiler found. Set up the Hargassner Nano integration first.",
    loading: "Loading …",
    fault: "Fault",
    fault_code: "Fault {code}",
    fault_text: "The boiler reports a fault. Details are on its display.",
    fault_none: "No fault",
    fault_unknown: "Fault status unknown",
    outside: "Outside",
    outside_avg: "Outside (average)",
    buffer: "Buffer",
    dhw: "Hot water",
    dhw_n: "Hot water {tank}",
    circuit: "Circuit {circuit}",
    pump_on: "Pump on",
    pump_off: "Pump off",
    pump_unknown: "Pump: unknown",
    pump_short_unknown: "Pump ?",
    dhw_on: "charging",
    dhw_off: "not charging",
    buffer_pump: "Return / buffer pump",
    dhw_pump: "Charging pump",
    stage_start: "Start",
    stage_ignite: "Ignite",
    stage_heat: "Heat",
    stage_embers: "Embers",
    stage_clean: "Clean",
    output: "Output",
    target: "Target",
    no_target: "no target",
    flue: "Flue gas",
    combustion: "Combustion chamber",
    return: "Return",
    o2: "Residual oxygen",
    draft: "Draft fan",
    top: "top",
    middle: "middle",
    bottom: "bottom",
    fill: "Charge level",
    flow: "Flow",
    room: "Room",
    stock: "In stock",
    of_capacity: "{percent}% of {value}",
    of_highest: "{percent}% of the highest recorded level ({value})",
    level_unknown: "To show the level, enter the silo capacity in the options of the card or dashboard.",
    stock_low: "Low stock",
    today: "Today",
    week: "Pellets burnt, last 7 days",
    average: "Ø per day",
    average_hint: "Average of the last {days} full days",
    lasts: "Lasts about",
    days: "{days} days",
    lasts_hint: "Stock divided by the average of the last {days} full days",
    burnt: "Burnt in total",
    energy: "Energy in total",
    no_statistics: "No statistics yet. Home Assistant collects them from the setup on, which takes a few hours.",
    statistics_failed: "Home Assistant does not provide statistics at the moment.",
    no_data: "no data",
    no_storage: "This boiler has no entities for a buffer or hot water tank.",
    no_circuits: "This boiler has no entities for heating circuits.",
    no_pellets: "This boiler has no entities for the pellet stock or consumption.",
    consumption_30: "Pellets burnt per day, last 30 days",
  },
  de: {
    system: "Heizungsanlage",
    boiler: "Kessel",
    storage: "Puffer & Warmwasser",
    storage_buffer: "Pufferspeicher",
    storage_dhw: "Warmwasser",
    circuits: "Heizkreise",
    pellets: "Pellets",
    details: "Alle Entitäten",
    temperatures: "Temperaturen",
    operation: "Betrieb",
    other: "Sonstiges",
    unknown: "unbekannt",
    unavailable: "nicht verfügbar",
    unknown_state: "Unbekannter Zustand",
    unknown_state_code: "Unbekannter Zustand (Nr. {code})",
    no_state: "Betriebszustand nicht verfügbar",
    since: "seit {time}",
    changed: "Letzte Änderung eines Werts",
    offline: "Nicht erreichbar",
    offline_text: "Keine Verbindung zur Heizung. Alle Werte sind gerade unbekannt.",
    no_boiler: "Keine Heizung gefunden. Richte zuerst die Integration „Hargassner Nano“ ein.",
    loading: "Wird geladen …",
    fault: "Störung",
    fault_code: "Störung {code}",
    fault_text: "Die Heizung meldet eine Störung. Näheres steht am Display der Heizung.",
    fault_none: "Keine Störung",
    fault_unknown: "Störungsstatus unbekannt",
    outside: "Außen",
    outside_avg: "Außen (Mittel)",
    buffer: "Puffer",
    dhw: "Warmwasser",
    dhw_n: "Boiler {tank}",
    circuit: "Heizkreis {circuit}",
    pump_on: "Pumpe läuft",
    pump_off: "Pumpe aus",
    pump_unknown: "Pumpe: unbekannt",
    pump_short_unknown: "Pumpe ?",
    dhw_on: "wird geladen",
    dhw_off: "lädt nicht",
    buffer_pump: "Rücklauf-/Puffer\u00adpumpe",
    dhw_pump: "Boilerlade\u00adpumpe",
    stage_start: "Start",
    stage_ignite: "Zünden",
    stage_heat: "Heizen",
    stage_embers: "Glut",
    stage_clean: "Reinigen",
    output: "Leistung",
    target: "Soll",
    no_target: "kein Sollwert",
    flue: "Abgas",
    combustion: "Brennraum",
    return: "Rücklauf",
    o2: "Rest\u00adsauerstoff",
    draft: "Saugzug",
    top: "oben",
    middle: "Mitte",
    bottom: "unten",
    fill: "Füllgrad",
    flow: "Vorlauf",
    room: "Raum",
    stock: "Vorrat",
    of_capacity: "{percent} % von {value}",
    of_highest: "{percent} % des höchsten aufgezeichneten Stands ({value})",
    level_unknown: "Für die Füllhöhe die Silogröße in den Optionen der Karte oder des Dashboards eintragen.",
    stock_low: "Vorrat niedrig",
    today: "Heute",
    week: "Verbrannte Pellets, letzte 7 Tage",
    average: "Ø pro Tag",
    average_hint: "Durchschnitt der letzten {days} vollen Tage",
    lasts: "Reicht noch etwa",
    days: "{days} Tage",
    lasts_hint: "Vorrat geteilt durch den Durchschnitt der letzten {days} vollen Tage",
    burnt: "Verbrannt gesamt",
    energy: "Energie gesamt",
    no_statistics: "Noch keine Statistik. Home Assistant sammelt sie ab der Einrichtung, das dauert ein paar Stunden.",
    statistics_failed: "Home Assistant liefert gerade keine Statistik.",
    no_data: "keine Daten",
    no_storage: "Diese Heizung hat keine Entitäten für Puffer oder Warmwasser.",
    no_circuits: "Diese Heizung hat keine Entitäten für Heizkreise.",
    no_pellets: "Diese Heizung hat keine Entitäten für Pelletvorrat oder Verbrauch.",
    consumption_30: "Verbrannte Pellets pro Tag, letzte 30 Tage",
  },
};

/** What the boiler does in each state: fire in the window, pellets in the auger, smoke, stage. */
const PHASES = {
  off: { fire: "none" },
  start_preparation: { fire: "none", stage: "start" },
  boiler_start: { fire: "none", stage: "start" },
  ignition_monitoring: { fire: "glow", stage: "ignite" },
  ignition: { fire: "ignite", stage: "ignite", feed: true, smoke: true },
  transition_full_firing: { fire: "small", stage: "heat", feed: true, smoke: true },
  full_firing: { fire: "full", stage: "heat", feed: true, smoke: true },
  ember_preservation: { fire: "embers", stage: "embers" },
  waiting_ash_removal: { fire: "embers", stage: "embers" },
  ash_removal: { fire: "ash", stage: "clean" },
  cleaning: { fire: "brush", stage: "clean" },
  // Only the Eco-HK and Eco-PK have these.
  ignition_test: { fire: "glow", stage: "ignite" },
  burnout: { fire: "embers", stage: "embers" },
  safety_limiter: { fire: "none" },
  manual: { fire: "none" },
  log_wood: { fire: "small", stage: "heat", smoke: true },
};
const STAGES = ["start", "ignite", "heat", "embers", "clean"];
const CIRCUITS = ["A", "1", "2", "3", "4", "5", "6", "B"];
/** Circuits drawn in the overview; the circuits card shows all of them. */
const MAX_SCENE_CIRCUITS = 4;
const TANKS = ["A", "1", "2", "3", "B"];
/** Hot water tanks drawn in the overview; the storage card shows all of them. */
const MAX_SCENE_TANKS = 3;
/** Without any new value for this long, the time of the last change is no longer shown as "live". */
const OLD_VALUES = 60 * 60 * 1000;
/** Share of the silo below which the stock counts as low. */
const LOW_STOCK = 0.15;

const SILO_FIELD = {
  name: "silo_capacity",
  selector: { number: { min: 100, max: 100000, step: 10, mode: "box", unit_of_measurement: "kg" } },
};

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

const esc = (value) =>
  String(value ?? "").replace(
    /[&<>"']/g,
    (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[char],
  );

const clamp = (value, low, high) => Math.min(high, Math.max(low, value));

const localeOf = (hass) => hass?.locale?.language || hass?.language || navigator.language || "en";

const langOf = (hass) => (localeOf(hass).toLowerCase().startsWith("de") ? "de" : "en");

function translate(hass, key, vars = {}) {
  let text = STRINGS[langOf(hass)][key] ?? STRINGS.en[key] ?? key;
  for (const [name, value] of Object.entries(vars)) text = text.replace(`{${name}}`, () => value);
  return text;
}

function deviceName(hass, deviceId) {
  const device = hass?.devices?.[deviceId];
  return device?.name_by_user || device?.name || "Hargassner";
}

/** Ids of all boilers, in the order of their names. */
function boilerDevices(hass) {
  const ids = new Set();
  for (const entity of Object.values(hass?.entities || {})) {
    if (entity.platform === DOMAIN && entity.device_id) ids.add(entity.device_id);
  }
  return [...ids].sort((a, b) => deviceName(hass, a).localeCompare(deviceName(hass, b)));
}

/** Name of an entity without the name of its device. */
function entityName(hass, entityId) {
  return hass.entities?.[entityId]?.name || hass.states[entityId]?.attributes?.friendly_name || entityId;
}

/** Entity ids of a boiler. Hidden entities stay hidden, as in every generated dashboard. */
function deviceEntities(hass, deviceId) {
  return Object.values(hass?.entities || {})
    .filter((entity) => entity.platform === DOMAIN && entity.device_id === deviceId && !entity.hidden)
    .map((entity) => entity.entity_id)
    .sort();
}

/** Translation keys the circuits share -> end of the entity key. */
const CIRCUIT_KEYS = {
  hc_flow_temp: "flow_temp",
  hc_flow_setpoint: "flow_setpoint",
  hc_pump: "pump",
  hc_room_temp: "room_temp",
  hc_room_setpoint: "room_setpoint",
};

/** Key of a circuit's value as in model.py: circuit 1 kept the keys of version 1. */
function circuitKey(circuit, part) {
  if (circuit === "1" && part === "pump") return "hk1_pump";
  if (circuit === "1" && part.startsWith("flow_")) return part;
  return `hc${circuit.toLowerCase()}_${part}`;
}

/** Circuits that have at least one entity. */
function circuitsOf(map) {
  return CIRCUITS.filter((circuit) => Object.values(CIRCUIT_KEYS).some((part) => map[circuitKey(circuit, part)]));
}

/** Key of a hot water tank's value ("temp", "pump") as in model.py: tank 1 has no number. */
function tankKey(tank, part) {
  return `dhw${tank === "1" ? "" : tank.toLowerCase()}_${part}`;
}

/** Hot water tanks that have at least one entity. */
function tanksOf(map) {
  return TANKS.filter((tank) => map[tankKey(tank, "temp")] || map[tankKey(tank, "pump")]);
}

/** Keys guessed from translation keys and names, in case the registry cannot be asked. */
function guessKeys(hass, ids) {
  const map = {};
  for (const id of ids) {
    const { translation_key: translationKey, name } = hass.entities[id];
    if (!translationKey) continue;
    const part = CIRCUIT_KEYS[translationKey];
    let key = translationKey === "error" ? "error_number" : translationKey;
    const number = /(?:^|\s)([AB1-6])(?:\s|$)/.exec(name || "")?.[1] || "1";
    if (part) key = circuitKey(number, part);
    if (translationKey.startsWith("dhw_n_")) key = tankKey(number, translationKey.slice(6));
    map[key] ??= id;
  }
  return map;
}

const KEY_CACHE = new Map();

/**
 * Map the integration's entity keys ("boiler_temp", "hc2_pump") to the entity ids of a boiler.
 *
 * The key is the end of the unique id. The entity list every page has does not contain it, so
 * the registry is asked once; the answer is kept until the entities of the boiler change.
 */
function entityKeys(hass, deviceId) {
  const ids = deviceEntities(hass, deviceId);
  const signature = ids.join("|");
  let entry = KEY_CACHE.get(deviceId);
  if (entry?.signature === signature) return entry;
  entry = { signature, map: null };
  KEY_CACHE.set(deviceId, entry);
  const load = async () => {
    if (!ids.length) return {};
    const rows = await hass.callWS({ type: "config/entity_registry/get_entries", entity_ids: ids });
    const map = {};
    for (const row of Object.values(rows)) {
      const prefix = `${row?.config_entry_id}_`;
      if (row?.unique_id?.startsWith(prefix)) map[row.unique_id.slice(prefix.length)] = row.entity_id;
    }
    return map;
  };
  entry.promise = load()
    .catch((err) => {
      console.debug("Hargassner Nano: entity registry not readable, using the names", err);
      return guessKeys(hass, ids);
    })
    .then((map) => (entry.map = map));
  return entry;
}

/** Colours of a temperature in °C, from cold to hot. */
const TEMPERATURE_STOPS = [
  [10, [47, 111, 214]],
  [24, [104, 108, 200]],
  [34, [186, 102, 140]],
  [44, [226, 124, 52]],
  [58, [224, 92, 38]],
  [72, [206, 52, 42]],
];
const UNKNOWN_COLOR = "#8d949b";

function temperatureColor(celsius) {
  if (celsius === null || celsius === undefined) return UNKNOWN_COLOR;
  const value = clamp(celsius, TEMPERATURE_STOPS[0][0], TEMPERATURE_STOPS.at(-1)[0]);
  const index = Math.max(1, TEMPERATURE_STOPS.findIndex(([high]) => value <= high));
  const [low, from] = TEMPERATURE_STOPS[index - 1];
  const [high, to] = TEMPERATURE_STOPS[index];
  const share = (value - low) / (high - low);
  return `rgb(${from.map((part, i) => Math.round(part + (to[i] - part) * share)).join(",")})`;
}

/** Change ``target`` into ``source`` node by node, so running animations are not restarted. */
function morph(target, source) {
  const before = [...target.childNodes];
  const after = [...source.childNodes];
  for (let i = 0; i < Math.max(before.length, after.length); i++) {
    const old = before[i];
    const fresh = after[i];
    if (!fresh) {
      old.remove();
    } else if (!old) {
      target.appendChild(fresh);
    } else if (
      old.nodeName !== fresh.nodeName ||
      (old.nodeType === Node.ELEMENT_NODE && old.getAttribute("data-key") !== fresh.getAttribute("data-key"))
    ) {
      old.replaceWith(fresh);
    } else if (old.nodeType === Node.ELEMENT_NODE) {
      for (const { name } of [...old.attributes]) {
        if (!fresh.hasAttribute(name)) old.removeAttribute(name);
      }
      for (const { name, value } of fresh.attributes) {
        if (old.getAttribute(name) !== value) old.setAttribute(name, value);
      }
      morph(old, fresh);
    } else if (old.data !== fresh.data) {
      old.data = fresh.data;
    }
  }
}

// ---------------------------------------------------------------------------
// Statistics of the recorder
// ---------------------------------------------------------------------------

const DAY = 24 * 60 * 60 * 1000;
const STATISTICS_AGE = 10 * 60 * 1000;
const STATISTICS_CACHE = new Map();

/** Long-term statistics of an entity, shared by all cards. ``rows`` is null until loaded. */
function statistics(hass, entityId, days, request) {
  const cacheKey = `${request.period}|${entityId}`;
  const old = STATISTICS_CACHE.get(cacheKey);
  if (old && Date.now() - old.time < STATISTICS_AGE) return old;
  const entry = { time: Date.now(), rows: old?.rows ?? null, promise: null, failed: false };
  STATISTICS_CACHE.set(cacheKey, entry);
  entry.promise = hass
    .callWS({
      type: "recorder/statistics_during_period",
      start_time: new Date(Date.now() - days * DAY).toISOString(),
      statistic_ids: [entityId],
      ...request,
    })
    .catch((err) => {
      console.debug("Hargassner Nano: statistics not available", err);
      entry.failed = true;
      return { [entityId]: entry.rows };
    })
    .then((result) => {
      entry.rows = result?.[entityId] || [];
      entry.promise = null;
    });
  return entry;
}

/** Consumption per day. Two days more than shown: the first one starts at this time of day. */
const dailyConsumption = (hass, entityId) => statistics(hass, entityId, 9, { period: "day", types: ["change", "state"] });

/** Highest level of the silo per month. */
const highestLevels = (hass, entityId) => statistics(hass, entityId, 365, { period: "month", types: ["max"] });

/** Calendar day (YYYY-MM-DD) in the time zone of the server, which the recorder uses. */
function serverDay(hass, time) {
  const options = { year: "numeric", month: "2-digit", day: "2-digit" };
  if (hass.config?.time_zone) options.timeZone = hass.config.time_zone;
  return new Intl.DateTimeFormat("en-CA", options).format(new Date(time));
}

// ---------------------------------------------------------------------------
// Icons (own drawings, 24 x 24)
// ---------------------------------------------------------------------------

const BLADE = "M12 10.8c-2-1.8-2.5-5.2-.6-6.9 1.6-1.4 4.1-.3 3.7 1.8-.3 2-1.6 3.6-3.1 5.1z";
const DROP = "M12 3.5c3 4 5.5 6.8 5.5 10.5a5.5 5.5 0 0 1-11 0c0-3.7 2.5-6.5 5.5-10.5z";
const ICONS = {
  flame: '<path d="M12 3c.8 3.6 5.2 5.4 5.2 10.6a5.2 5.2 0 0 1-10.4 0c0-2.1 1-3.5 2.1-4.4.2 1.5.8 2.3 1.6 2.5C9.9 8.6 10.6 5.6 12 3z"/>',
  flue: '<path d="M8 20.5V11h8v9.5M6.5 11h11"/><path d="M10.5 8c-.8-1.5 1.3-2 .6-4M14 8c-.6-1.2 1-1.7.5-3.2"/>',
  chamber: '<rect x="4" y="5" width="16" height="14" rx="2.5"/><path d="M12 8.5c.4 1.8 2.8 2.7 2.8 5.2a2.8 2.8 0 0 1-5.6 0c0-1.2.6-1.9 1.2-2.3.2.7.4 1 .8 1.1-.2-1.5.1-2.9.8-4z"/>',
  return: '<path d="M9 6.5 4.5 11 9 15.5"/><path d="M5 11h9.5a4.5 4.5 0 0 1 0 9H11"/>',
  oxygen: '<circle cx="9" cy="11" r="5"/><circle cx="17" cy="15.5" r="3"/>',
  fan: `<g fill="currentColor" stroke="none"><path d="${BLADE}"/><path d="${BLADE}" transform="rotate(120 12 12)"/><path d="${BLADE}" transform="rotate(240 12 12)"/></g><circle cx="12" cy="12" r="1.6"/>`,
  silo: '<path d="M6 4h12v9.5L14 19h-4l-4-5.5z"/><path d="M6 9.5h12M12 19v2"/>',
  radiator: '<path d="M5 8v11M9.7 8v11M14.3 8v11M19 8v11M5 10.5h14M5 16.5h14"/><path d="M8.5 5.5c-.8-1.2.8-1.5 0-3M15.5 5.5c-.8-1.2.8-1.5 0-3"/>',
  tank: '<path d="M6.5 6.5c0-1.9 2.5-3 5.5-3s5.5 1.1 5.5 3v11c0 1.9-2.5 3-5.5 3s-5.5-1.1-5.5-3z"/><path d="M6.5 12c1.8-1.2 3.7 1.2 5.5 0s3.7 1.2 5.5 0"/>',
  alert: '<path d="M12 4 2.8 19.5h18.4z"/><path d="M12 10v4.5M12 17v.1"/>',
  check: '<circle cx="12" cy="12" r="8.5"/><path d="m8.3 12.3 2.6 2.6 4.8-5.3"/>',
  question: '<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.6c0-1.5 1.1-2.5 2.5-2.5s2.5 1 2.5 2.3c0 1.9-2.6 2-2.6 4M12 16.6v.1"/>',
  house: '<path d="M3.8 11.8 12 5l8.2 6.8"/><path d="M6 10.2V19h12v-8.8"/>',
  bolt: '<path d="M13 3 6 13.5h5L10 21l8-11h-5.5z"/>',
  sum: '<path d="M17.5 5H7l5.5 7L7 19h10.5"/>',
  calendar: '<rect x="4" y="5.5" width="16" height="14" rx="2"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>',
  average: '<circle cx="12" cy="12" r="6.5"/><path d="M6.5 18.5 17.5 5.5"/>',
  pump: '<circle cx="12" cy="12" r="8.5"/><path d="M8.5 7.5 18 12l-9.5 4.5z"/>',
};

const icon = (name, extra = "") =>
  `<svg class="icon${extra ? ` ${extra}` : ""}" viewBox="0 0 24 24" aria-hidden="true">${ICONS[name]}</svg>`;

// ---------------------------------------------------------------------------
// Drawings shared by several cards
// ---------------------------------------------------------------------------

const FLAMES = [
  ["outer", "M0 0C-22 0-29-17-21-35c3 5 7 6 8 3C-15-48-4-58 2-76c3 15 24 26 23 50C24-9 15 0 0 0Z"],
  ["middle", "M0 0C-15 0-20-12-14-24c2 4 5 4 6 1C-9-35-2-42 2-54c3 12 16 19 15 35C16-6 10 0 0 0Z"],
  ["core", "M0 0c-8 0-11-7-7-14 1 2 3 2 4 0-1-8 2-12 4-19 2 8 9 12 8 21C8-4 6 0 0 0Z"],
];

/** The fire at its current strength; (0, 0) is the middle of the grate. */
function fire(phase, output) {
  const embers = `<g class="embers">${[-22, -12, -1, 10, 21]
    .map((x, i) => `<ellipse cx="${x}" cy="${i % 2 ? -2 : -3.5}" rx="7" ry="4" style="animation-delay:${-i * 0.7}s"/>`)
    .join("")}</g>`;
  const flame = (x, scale, delay) =>
    `<g transform="translate(${x} 0) scale(${scale.toFixed(2)})">${FLAMES.map(
      ([name, path], i) => `<path class="flame ${name}" fill="url(#g-${name})" d="${path}" style="animation-delay:${(delay - i * 0.23).toFixed(2)}s"/>`,
    ).join("")}</g>`;
  const sparks = (count) =>
    `<g class="sparks">${[-14, 9, -4, 17, 3]
      .slice(0, count)
      .map((x, i) => `<circle cx="${x}" cy="-18" r="${i % 2 ? 1.1 : 1.6}" style="animation-delay:${(-i * 0.55).toFixed(2)}s"/>`)
      .join("")}</g>`;
  const igniter = '<path class="igniter" d="M-34-2h16"/>';
  switch (phase?.fire) {
    case "full": {
      // Without a value the flame has a medium height; the number next to it says "unknown".
      const strength = 0.55 + 0.45 * clamp((output ?? 50) / 100, 0, 1);
      return `<g data-key="full">${embers}${flame(-14, strength * 0.62, -0.5)}${flame(15, strength * 0.68, -0.9)}${flame(0, strength, 0)}${sparks(5)}</g>`;
    }
    case "small":
      return `<g data-key="small">${embers}${flame(-9, 0.4, -0.4)}${flame(8, 0.52, 0)}${sparks(3)}</g>`;
    case "ignite":
      return `<g data-key="ignite">${embers}${igniter}${flame(-4, 0.34, 0)}${sparks(5)}</g>`;
    case "glow":
      return `<g data-key="glow">${embers}${igniter}</g>`;
    case "embers":
      return `<g data-key="embers">${embers}${sparks(2)}</g>`;
    case "ash":
      return `<g data-key="ash"><path class="ashes" d="M-26 0c4-7 10-3 13-7s9-3 13 0 9-2 13 2 9 1 13 5z"/><g class="ash-fall">${[-18, -7, 4, 15]
        .map((x, i) => `<circle cx="${x}" cy="4" r="1.5" style="animation-delay:${(-i * 0.4).toFixed(1)}s"/>`)
        .join("")}</g></g>`;
    case "brush":
      return '<g data-key="brush"><g class="brush"><path d="M0-58v34"/><path class="bristles" d="M-13-24h26l3 20h-32z"/><path class="hair" d="M-7-20v14M0-20v14M7-20v14"/></g></g>';
    default:
      return '<g data-key="none"><path class="ashes cold" d="M-24 0c5-4 11-2 15-4s9-1 12 0 10 0 21 4z"/></g>';
  }
}

const gradient = (id, stops) =>
  `<linearGradient id="${id}" x1="0" y1="1" x2="0" y2="0">${stops.map(([offset, color]) => `<stop offset="${offset}" stop-color="${color}"/>`).join("")}</linearGradient>`;

const FIRE_DEFS = `<defs>
  ${gradient("g-outer", [[0, "#ff9d2e"], [0.55, "#ff6a1f"], [1, "#e63b1c"]])}
  ${gradient("g-middle", [[0, "#ffd75a"], [1, "#ff9326"]])}
  ${gradient("g-core", [[0, "#fffbe0"], [1, "#ffe27a"]])}
  ${gradient("g-cabinet", [[0, "#3a424b"], [1, "#66707c"]])}
  ${gradient("g-chamber", [[0, "#5a2410"], [0.6, "#22140f"], [1, "#15100e"]])}
  ${gradient("g-chamber-cold", [[0, "#34383d"], [1, "#1b1e21"]])}
  <radialGradient id="g-glow"><stop offset="0" stop-color="#ff7a26"/><stop offset="1" stop-color="#ff7a26" stop-opacity="0"/></radialGradient>
</defs>`;

/** Window of the combustion chamber, 82 x 82 around (0, 0). Without a known state: "?". */
function fireWindow(operation, output) {
  const { known, phase } = operation;
  const lit = known && !["none", "ash", "brush"].includes(phase.fire);
  return `
    <rect x="-41" y="-41" width="82" height="82" rx="17" class="window-frame"/>
    <svg x="-36" y="-36" width="72" height="72" viewBox="-36 -36 72 72">
      <rect x="-36" y="-36" width="72" height="72" rx="13" fill="url(#${lit ? "g-chamber" : "g-chamber-cold"})"/>
      <ellipse class="glow${lit ? "" : " off"}" cx="0" cy="28" rx="48" ry="50" fill="url(#g-glow)"/>
      <path class="grate" d="M-27 30h54"/>
      ${known ? `<g transform="translate(0 28) scale(.78)">${fire(phase, output)}</g>` : '<text class="question" x="0" y="13">?</text>'}
    </svg>
    <path class="reflection" d="M-28-18c2-6 6-10 12-11"/>`;
}

/**
 * Colours of a tank from top to bottom. ``values``: °C, null for a probe without a value,
 * undefined for a probe that does not exist.
 */
function tankColors(id, values) {
  const probes = values
    .map((value, i) => ({ value, offset: values.length === 1 ? 0.5 : 0.12 + (0.76 * i) / (values.length - 1) }))
    .filter(({ value }) => value !== undefined);
  const stops = (probes.length ? probes : [{ value: null, offset: 0.5 }])
    .map(({ value, offset }) => `<stop offset="${offset.toFixed(2)}" style="stop-color:${temperatureColor(value)}"/>`)
    .join("");
  return `<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">${stops}</linearGradient>`;
}

/** Moving water in a tank whose pump runs. */
function waves(x, width, tops) {
  return tops
    .map((top, i) => {
      const curve = "q10-7 20 0t20 0".repeat(Math.ceil(width / 40) + 1);
      return `<path class="wave${i % 2 ? " second" : ""}" d="M${x - (i % 2 ? 40 : 0)} ${top}${curve}v14H${x - 40}z"/>`;
    })
    .join("");
}

/**
 * Silo with its pellets. A stock without a known level has no surface and a dashed outline:
 * neither full nor empty. Without a stock the silo stays blank.
 */
function siloContent(clip, shape, value, share, pellets, grain, height) {
  let content = value.known ? `<g data-key="unknown" class="no-level">${grain}</g>` : "";
  if (share !== null) content = `<g data-key="level" class="level" style="transform:translateY(${((1 - share) * height).toFixed(1)}px)">${pellets}</g>`;
  return `<path class="silo" d="${shape}"/><g clip-path="url(#${clip})">${content}</g><path class="silo-edge${share === null ? " unknown" : ""}" d="${shape}"/>`;
}

/** Radiator, 44 x 36, with rising heat while the pump runs. */
function radiator(celsius, flow) {
  const color = temperatureColor(celsius);
  const fins = [0, 9, 18, 27, 36].map((x) => `<rect class="fin" x="${x}" y="2" width="8" height="32" rx="3.5" style="fill:${color}"/>`).join("");
  const heat = [9, 22, 35].map((x, i) => `<path class="heat${flow === "on" ? " on" : ""}" d="M${x}-3c-3-3 3-5 0-9" style="animation-delay:${(-i * 0.7).toFixed(1)}s"/>`).join("");
  return `${fins}<path class="fin" d="M2 8h40v3H2zM2 25h40v3H2z" style="fill:${color}"/>${heat}`;
}

// ---------------------------------------------------------------------------
// Shared styles
// ---------------------------------------------------------------------------

const BASE_CSS = `
  :host { display: block; }
  ha-card { overflow: hidden; position: relative; height: 100%; box-sizing: border-box; }
  .root {
    --hg-ember: #d9541e; --hg-green: #1f9254; --hg-red: #d03b2f; --hg-amber: #a86400; --hg-pellet: #b0661a;
    --hg-unknown: #6a7077;
    --hg-soft: color-mix(in srgb, var(--primary-text-color) 6%, transparent);
    --hg-line: color-mix(in srgb, var(--primary-text-color) 14%, transparent);
    --hg-surface: var(--ha-card-background, var(--card-background-color, #fff));
    padding: 16px 14px; color: var(--primary-text-color); line-height: 1.3;
  }
  .root.dark { --hg-ember: #ff8a4c; --hg-green: #4cc587; --hg-red: #ff7b6e; --hg-amber: #f0b04a; --hg-pellet: #d98f45; --hg-unknown: #a2a8af; }
  svg { display: block; }
  svg text { font-family: inherit; fill: var(--primary-text-color); }
  .clear { fill: transparent; }
  .icon { width: 20px; height: 20px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
  [data-more] { cursor: pointer; -webkit-tap-highlight-color: transparent; }
  [data-more]:focus { outline: none; }
  [data-more]:focus-visible { outline: 2px solid var(--primary-color); outline-offset: 2px; border-radius: 8px; }
  .header { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; }
  .header > div:first-child { min-width: 0; }
  .title { display: flex; align-items: center; gap: 8px; font-size: 1.2rem; font-weight: 600; line-height: 1.25; overflow-wrap: anywhere; }
  .title .icon { width: 22px; height: 22px; color: var(--hg-ember); }
  .subtitle { margin-top: 3px; font-size: .9rem; color: var(--secondary-text-color); overflow-wrap: anywhere; }
  .since { white-space: nowrap; }
  .subtitle b { color: var(--primary-text-color); font-weight: 600; }
  .badge { display: inline-flex; align-items: center; gap: 6px; padding: 4px 10px; border-radius: 999px; font-size: .78rem; white-space: nowrap; background: var(--hg-soft); color: var(--secondary-text-color); }
  .dot { width: 8px; height: 8px; border-radius: 50%; flex: none; background: var(--hg-green); animation: hg-ping 2.8s ease-out infinite; }
  .dot.off { background: var(--hg-red); animation: none; }
  .dot.old { background: var(--hg-unknown); animation: none; }
  .pills { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
  .pills:empty { display: none; }
  .pill { display: inline-flex; align-items: center; gap: 6px; padding: 5px 12px 5px 8px; border-radius: 999px; font-size: .84rem; background: var(--hg-soft); }
  .pill .icon { width: 18px; height: 18px; }
  .pill.ok .icon { color: var(--hg-green); }
  .pill.unknown { color: var(--secondary-text-color); }
  .pill.low .icon { color: var(--hg-amber); }
  .banner { display: flex; align-items: center; gap: 12px; margin-top: 12px; padding: 12px; border-radius: 14px; font-size: .9rem; }
  .banner > div { min-width: 0; overflow-wrap: anywhere; }
  .banner b { display: block; font-size: 1rem; }
  .banner .icon { width: 30px; height: 30px; }
  .banner.fault { background: color-mix(in srgb, var(--hg-red) 15%, transparent); box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--hg-red) 45%, transparent); }
  .banner.fault .icon { color: var(--hg-red); animation: hg-alarm 1.6s ease-in-out infinite; }
  .banner.offline { background: var(--hg-soft); color: var(--secondary-text-color); }
  .tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(108px, 1fr)); gap: 8px; margin-top: 14px; }
  .tile { min-width: 0; padding: 10px; border-radius: 12px; background: var(--hg-soft); }
  .tile .name { display: flex; align-items: center; gap: 5px; font-size: .76rem; line-height: 1.2; color: var(--secondary-text-color); hyphens: manual; }
  .tile .name span { min-width: 0; overflow-wrap: break-word; }
  .tile .icon { width: 17px; height: 17px; }
  .tile b { display: block; margin-top: 4px; font-size: 1.05rem; font-weight: 600; overflow-wrap: break-word; }
  .tile.none b, .value.none { color: var(--hg-unknown); font-weight: 500; font-size: .9rem; }
  .section-title { margin: 18px 0 8px; font-size: .86rem; font-weight: 600; color: var(--secondary-text-color); }
  .empty { display: flex; align-items: center; gap: 12px; padding: 8px 2px; color: var(--secondary-text-color); }
  .empty .icon { width: 32px; height: 32px; }
  .spin { transform-box: fill-box; transform-origin: center; animation: hg-spin 1.8s linear infinite; }
  .bar { position: relative; height: 10px; margin: 7px 0 6px; border-radius: 999px; background: var(--hg-line); }
  .bar-fill { height: 100%; border-radius: 999px; transition: width 1.2s ease-out, background 1.2s; }
  .mark { position: absolute; top: -4px; width: 3px; height: 18px; margin-left: -1.5px; border-radius: 2px; background: var(--primary-text-color); box-shadow: 0 0 0 2px var(--hg-surface); transition: left 1.2s ease-out; }

  .window-frame { fill: #20262c; stroke: rgba(255,255,255,.22); stroke-width: 1.5; }
  .reflection { fill: none; stroke: rgba(255,255,255,.4); stroke-width: 3; stroke-linecap: round; }
  .grate { stroke: #77808a; stroke-width: 3; stroke-linecap: round; stroke-dasharray: 5 4; }
  svg text.question { fill: #c6ccd2; font-size: 38px; font-weight: 600; text-anchor: middle; }
  .flame { transform-box: fill-box; transform-origin: 50% 100%; animation: hg-flame 1.1s ease-in-out infinite alternate; }
  .flame.middle { animation-duration: .83s; }
  .flame.core { animation-duration: .61s; }
  .embers ellipse { fill: #ff6a24; animation: hg-ember 2.6s ease-in-out infinite; }
  .embers ellipse:nth-child(even) { fill: #d8401a; }
  .glow { opacity: .6; animation: hg-glow 2.2s ease-in-out infinite; }
  .glow.off { display: none; }
  .sparks circle { fill: #ffcf6b; opacity: 0; animation: hg-spark 2.4s ease-out infinite; }
  .igniter { stroke: #ffd98a; stroke-width: 5; stroke-linecap: round; animation: hg-ember .9s ease-in-out infinite; }
  .ashes { fill: #a9a49d; }
  .ashes.cold { fill: #6d7176; }
  .ash-fall circle { fill: #c9c4bc; animation: hg-ash 1.6s ease-in infinite; }
  .brush { stroke: #b9c0c7; stroke-width: 4; stroke-linecap: round; fill: none; animation: hg-brush 1.5s ease-in-out infinite alternate; }
  .brush .bristles { fill: #d8b98a; stroke: none; }
  .brush .hair { stroke: #8c6a3c; stroke-width: 1.5; }

  .tank-edge { fill: none; stroke: rgba(0,0,0,.22); stroke-width: 2; }
  .dark .tank-edge { stroke: rgba(255,255,255,.28); }
  stop { transition: stop-color 1.5s; }
  svg .tank-number, svg .tank-name, svg .tank-missing { fill: #fff; text-anchor: middle; paint-order: stroke; stroke: rgba(0,0,0,.45); stroke-width: 2.6px; stroke-linejoin: round; }
  svg .tank-number { font-size: 15px; font-weight: 600; }
  svg .tank-name { font-size: 12px; }
  svg .tank-missing { font-size: 12.5px; font-style: italic; }
  .wave { fill: rgba(255,255,255,.2); animation: hg-wave 3.2s linear infinite; }
  .wave.second { animation-duration: 4.7s; animation-name: hg-wave-back; opacity: .8; }
  .sign { fill: rgba(255,255,255,.88); }
  .fin, .body { transition: fill 1.5s; }
  .heat { fill: none; stroke: var(--hg-ember); stroke-width: 2; stroke-linecap: round; opacity: 0; }
  .heat.on { opacity: .8; animation: hg-heat 2.2s ease-out infinite; }
  .silo { fill: var(--hg-soft); }
  .silo-edge { fill: none; stroke: var(--secondary-text-color); stroke-width: 2.2; stroke-linejoin: round; opacity: .7; }
  .silo-edge.unknown { stroke-dasharray: 6 4; }
  .no-level { opacity: .55; }
  .level { transition: transform 1.2s ease-out; }
  .pellets { fill: #c98f4e; }
  .grain { fill: none; stroke: #9c6628; stroke-width: 3.5; stroke-linecap: round; stroke-dasharray: 5 7; opacity: .55; }

  .paused * { animation-play-state: paused !important; }
  @keyframes hg-spin { to { transform: rotate(360deg); } }
  @keyframes hg-ping { 0% { box-shadow: 0 0 0 0 color-mix(in srgb, var(--hg-green) 55%, transparent); } 70%, 100% { box-shadow: 0 0 0 8px transparent; } }
  @keyframes hg-alarm { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.14); } }
  @keyframes hg-flame { 0% { transform: scale(1, .9) skewX(-3deg); } 50% { transform: scale(.93, 1.06) skewX(2.5deg); } 100% { transform: scale(1.05, .97) skewX(-1.5deg); } }
  @keyframes hg-ember { 0%, 100% { opacity: 1; } 50% { opacity: .45; } }
  @keyframes hg-glow { 0%, 100% { opacity: .45; } 50% { opacity: .75; } }
  @keyframes hg-spark { 0% { opacity: 0; transform: translateY(0); } 15% { opacity: 1; } 100% { opacity: 0; transform: translate(5px, -56px); } }
  @keyframes hg-ash { 0% { opacity: 0; transform: translateY(-6px); } 30% { opacity: 1; } 100% { opacity: 0; transform: translateY(9px); } }
  @keyframes hg-brush { from { transform: translateX(-17px) rotate(6deg); } to { transform: translateX(17px) rotate(-6deg); } }
  @keyframes hg-smoke { 0% { opacity: 0; transform: translateY(6px) scale(.5); } 25% { opacity: .3; } 100% { opacity: 0; transform: translate(9px, -20px) scale(1.7); } }
  @keyframes hg-flow { to { stroke-dashoffset: -14; } }
  @keyframes hg-feed { to { stroke-dashoffset: -11; } }
  @keyframes hg-heat { 0% { opacity: 0; transform: translateY(4px); } 40% { opacity: .9; } 100% { opacity: 0; transform: translateY(-5px); } }
  @keyframes hg-wave { to { transform: translateX(-40px); } }
  @keyframes hg-wave-back { to { transform: translateX(40px); } }
  @keyframes hg-grow { from { transform: scaleY(0); } }
  @keyframes hg-fall { 0% { opacity: 0; transform: translateY(-5px); } 25%, 75% { opacity: 1; } 100% { opacity: 0; transform: translateY(12px); } }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation: none !important; transition: none !important; }
  }
`;

// ---------------------------------------------------------------------------
// Base card
// ---------------------------------------------------------------------------

class HargassnerBaseCard extends HTMLElement {
  constructor() {
    super();
    const shadow = this.attachShadow({ mode: "open" });
    shadow.innerHTML = `<style>${BASE_CSS}${this.constructor.styles}</style><ha-card><div class="root"></div></ha-card>`;
    this._root = shadow.querySelector(".root");
    this._config = {};
    this._keys = {};
    this._width = 0;
    this._visible = true;
    shadow.addEventListener("click", (ev) => this._open(ev));
    shadow.addEventListener("keydown", (ev) => {
      if ((ev.key === "Enter" || ev.key === " ") && this._open(ev)) ev.preventDefault();
    });
  }

  static styles = "";

  static getStubConfig(hass) {
    const [device] = boilerDevices(hass);
    return device ? { device_id: device } : {};
  }

  static get editorSchema() {
    return [{ name: "device_id", selector: { device: { integration: DOMAIN } } }];
  }

  static getConfigElement() {
    const editor = document.createElement("hargassner-card-editor");
    editor.schema = this.editorSchema;
    return editor;
  }

  setConfig(config) {
    if (!config || typeof config !== "object") throw new Error("Invalid configuration");
    if (config.silo_capacity !== undefined && !(Number(config.silo_capacity) > 0)) {
      throw new Error("silo_capacity must be a number of kilograms greater than 0");
    }
    this._config = { ...config };
    this.invalidate();
  }

  set hass(hass) {
    const old = this._hass;
    this._hass = hass;
    if (!old || this._changed(old, hass)) this.invalidate();
  }

  get hass() {
    return this._hass;
  }

  /** Home Assistant sets hass on every state change of the whole house. */
  _changed(old, hass) {
    return (
      old.entities !== hass.entities ||
      old.devices !== hass.devices ||
      old.locale !== hass.locale ||
      old.formatEntityState !== hass.formatEntityState ||
      old.themes?.darkMode !== hass.themes?.darkMode ||
      Object.values(this._keys).some((id) => old.states[id] !== hass.states[id])
    );
  }

  connectedCallback() {
    this._width = this.clientWidth;
    // Relative times need a refresh even without new values.
    this._ticker = setInterval(() => this.invalidate(), 60000);
    this._resize = new ResizeObserver(([entry]) => {
      const width = Math.round(entry.contentRect.width);
      if (!width) return;
      const relayout = this.layoutOf(width) !== this.layoutOf(this._width);
      this._width = width;
      // Not at once: a new height inside the observer would be reported as an error.
      if (relayout) requestAnimationFrame(() => this.invalidate());
    });
    this._resize.observe(this);
    // Nothing moves while the card is scrolled out of view.
    this._intersection = new IntersectionObserver((entries) => {
      this._visible = entries.at(-1).isIntersecting;
      this._root.classList.toggle("paused", !this._visible);
    });
    this._intersection.observe(this);
    this.invalidate();
  }

  disconnectedCallback() {
    clearInterval(this._ticker);
    this._resize?.disconnect();
    this._intersection?.disconnect();
  }

  getCardSize() {
    return 6;
  }

  getGridOptions() {
    // "full": also fill sections that span several columns.
    return { columns: "full", min_columns: 12, rows: "auto" };
  }

  /** Name of the arrangement for a width; the card is rendered again when it changes. */
  layoutOf() {
    return "";
  }

  // -- values -------------------------------------------------------------------

  get deviceId() {
    const devices = boilerDevices(this._hass);
    const chosen = this._config.device_id;
    // A card that names a boiler never shows the values of another one.
    if (chosen) return devices.includes(chosen) ? chosen : undefined;
    return devices[0];
  }

  t(key, vars) {
    return translate(this._hass, key, vars);
  }

  has(...keys) {
    return keys.some((key) => this._keys[key]);
  }

  /** A value with everything needed to show it. ``known`` is false without a usable state. */
  read(key) {
    const id = this._keys[key];
    const state = id ? this._hass.states[id] : undefined;
    const raw = state?.state;
    const gone = !state || raw === "unavailable";
    const known = !gone && raw !== "unknown" && raw !== "";
    const number = known ? Number(raw) : NaN;
    return {
      id,
      exists: Boolean(id),
      gone,
      known,
      state: raw,
      number: Number.isFinite(number) ? number : null,
      unit: state?.attributes?.unit_of_measurement || "",
      text: known ? this.format(state) : this.t(gone ? "unavailable" : "unknown"),
      changed: state?.last_changed,
      attributes: state?.attributes || {},
    };
  }

  format(state) {
    // A normal space: narrow tiles may put the unit on the next line.
    if (this._hass.formatEntityState) return this._hass.formatEntityState(state).replaceAll("\u00a0", " ");
    const unit = state.attributes.unit_of_measurement;
    return unit ? `${state.state} ${unit}` : state.state;
  }

  number(value, digits = 0) {
    return new Intl.NumberFormat(localeOf(this._hass), { maximumFractionDigits: digits, minimumFractionDigits: digits }).format(value);
  }

  /** Temperature in °C, whatever unit is shown: null without a value, undefined without an entity. */
  celsius(value) {
    if (!value.exists) return undefined;
    if (value.number === null) return null;
    return value.unit === "°F" ? ((value.number - 32) * 5) / 9 : value.number;
  }

  /** A setpoint. The boiler reports 0 while it asks for no heat. */
  target(key) {
    const value = this.read(key);
    const celsius = this.celsius(value);
    if (celsius === null || celsius === undefined) return { ...value, celsius: null };
    return Math.round(celsius) === 0 ? { ...value, text: this.t("no_target"), celsius: null } : { ...value, celsius };
  }

  /** "on", "off", "unknown", or undefined if the pump has no entity. */
  pump(key) {
    const value = this.read(key);
    if (!value.exists) return undefined;
    return value.state === "on" || value.state === "off" ? value.state : "unknown";
  }

  pumpText(status) {
    return this.t(`pump_${status}`);
  }

  /** The state of the boiler in words and as a phase; ``known`` only for a state the card knows. */
  operation() {
    const value = this.read("state");
    if (!value.exists || value.gone) return { ...value, known: false, label: this.t("no_state"), phase: null };
    const phase = value.known ? PHASES[value.state] : undefined;
    if (phase) return { ...value, label: value.text, phase };
    const code = value.attributes.code ?? null;
    const label = code === null ? this.t("unknown_state") : this.t("unknown_state_code", { code });
    return { ...value, known: false, label, phase: null };
  }

  /** The fault: "fault", "none", "unknown", or undefined if the boiler has no such entities. */
  fault() {
    const status = this.read("error_status");
    const message = this.read("error_number");
    if (!status.exists && !message.exists) return { level: undefined };
    const id = status.id || message.id;
    const code = Number(status.attributes.code ?? message.attributes.code ?? NaN);
    if (status.state === "on" || code > 0) {
      const text = code > 0 ? status.attributes.description || (message.known ? message.text : "") : "";
      return { level: "fault", id, code: code > 0 ? code : null, text };
    }
    // Only a value that says so counts as "no fault".
    const fine = status.exists ? status.state === "off" : message.known && code === 0;
    return { level: fine ? "none" : "unknown", id };
  }

  get offline() {
    const ids = Object.values(this._keys);
    return ids.length > 0 && ids.every((id) => (this._hass.states[id]?.state ?? "unavailable") === "unavailable");
  }

  /** Stock of pellets. ``share`` is its part of the capacity or of the highest level, or null. */
  silo() {
    const value = this.read("pellet_silo");
    const result = { value, share: null, reference: null, fixed: false, loading: false };
    if (!value.exists) return result;
    if (this._config.silo_capacity) {
      const perKilogram = { t: 0.001, g: 1000, lb: 2.204623, st: 0.157473 }[value.unit] ?? 1;
      result.reference = Number(this._config.silo_capacity) * perKilogram;
      result.fixed = true;
    } else {
      const rows = this.load(highestLevels(this._hass, value.id));
      result.loading = !rows;
      const highest = Math.max(0, ...(rows || []).map((row) => Number(row.max) || 0));
      if (highest > 0) result.reference = Math.max(highest, value.number ?? 0);
    }
    if (value.number !== null && result.reference) result.share = clamp(value.number / result.reference, 0, 1);
    return result;
  }

  /** Rows of a statistics entry; the card is rendered again once they have arrived. */
  load(entry) {
    entry.promise?.then(() => this.invalidate());
    return entry.rows;
  }

  ago(time) {
    const minutes = Math.max(0, Math.round((Date.now() - time) / 60000));
    const format = new Intl.RelativeTimeFormat(localeOf(this._hass), { numeric: "auto", style: "short" });
    if (minutes < 60) return format.format(-minutes, "minute");
    if (minutes < 1440) return format.format(-Math.round(minutes / 60), "hour");
    return format.format(-Math.round(minutes / 1440), "day");
  }

  clock(time) {
    const date = new Date(time);
    if (Number.isNaN(date.getTime())) return "";
    const options = { hour: "2-digit", minute: "2-digit" };
    const format = this._hass.locale?.time_format;
    if (format === "12" || format === "24") options.hour12 = format === "12";
    if (date.toDateString() !== new Date().toDateString()) Object.assign(options, { day: "numeric", month: "numeric" });
    return new Intl.DateTimeFormat(localeOf(this._hass), options).format(date);
  }

  // -- rendering ----------------------------------------------------------------

  invalidate() {
    if (!this._hass || this._queued) return;
    this._queued = true;
    queueMicrotask(() => {
      this._queued = false;
      this._render();
    });
  }

  _render() {
    const { deviceId } = this;
    const entry = deviceId ? entityKeys(this._hass, deviceId) : null;
    let html;
    if (!entry) {
      this._keys = {};
      html = this.message("question", this.t("no_boiler"));
    } else if (!entry.map) {
      entry.promise.then(() => this.invalidate());
      html = this.message("flame", this.t("loading"));
    } else {
      this._keys = entry.map;
      html = this.body(deviceId);
    }
    const template = document.createElement("template");
    template.innerHTML = html;
    morph(this._root, template.content);
    this._root.classList.toggle("dark", Boolean(this._hass.themes?.darkMode));
  }

  message(name, text) {
    return `<div class="empty">${icon(name)}<span>${esc(text)}</span></div>`;
  }

  /** Open the details of the entity a click or key belongs to. */
  _open(ev) {
    const target = ev.composedPath().find((el) => el instanceof Element && el.hasAttribute("data-more"));
    if (!target) return false;
    const detail = { entityId: target.getAttribute("data-more") };
    this.dispatchEvent(new CustomEvent("hass-more-info", { bubbles: true, composed: true, detail }));
    return true;
  }

  /** Attributes that make an element open the entity. */
  more(id, label) {
    return id ? ` data-more="${esc(id)}" role="button" tabindex="0" aria-label="${esc(String(label).replaceAll("\u00ad", ""))}"` : "";
  }

  header(name, title, subtitle = "", badge = "") {
    return `<div class="header"><div><div class="title">${icon(name)}<span>${esc(title)}</span></div>${subtitle ? `<div class="subtitle">${subtitle}</div>` : ""}</div>${badge}</div>`;
  }

  stateLine(operation) {
    const time = operation.known ? this.clock(operation.changed) : "";
    return `<b>${esc(operation.label)}</b>${time ? ` <span class="since">${esc(this.t("since", { time }))}</span>` : ""}`;
  }

  /** When a value last changed, or that the boiler cannot be reached. */
  changedBadge() {
    if (this.offline) return `<div class="badge"><span class="dot off"></span>${esc(this.t("offline"))}</div>`;
    const times = Object.values(this._keys)
      .map((id) => Date.parse(this._hass.states[id]?.last_updated))
      .filter(Number.isFinite);
    if (!times.length) return "";
    const old = Date.now() - Math.max(...times) > OLD_VALUES;
    return `<div class="badge" title="${esc(this.t("changed"))}"><span class="dot${old ? " old" : ""}"></span>${esc(this.ago(Math.max(...times)))}</div>`;
  }

  /** Banner for a fault or a lost connection; empty otherwise. */
  banner() {
    if (this.offline) return `<div class="banner offline" data-key="offline">${icon("question")}<div>${esc(this.t("offline_text"))}</div></div>`;
    const fault = this.fault();
    if (fault.level !== "fault") return "";
    const title = fault.code ? this.t("fault_code", { code: fault.code }) : this.t("fault");
    const text = fault.text || this.t("fault_text");
    return `<div class="banner fault" data-key="fault"${this.more(fault.id, `${title}: ${text}`)}>${icon("alert")}<div><b>${esc(title)}</b>${esc(text)}</div></div>`;
  }

  /** Name of a hot water tank. The number only matters if there are several. */
  tankName(tank, single) {
    return tanksOf(this._keys).length > 1 ? this.t("dhw_n", { tank }) : this.t(single);
  }

  tile(key, name, label, spin = false) {
    const value = this.read(key);
    if (!value.exists) return "";
    return `<div class="tile${value.known ? "" : " none"}" data-key="${key}"${this.more(value.id, `${label}: ${value.text}`)}><div class="name">${icon(name, spin ? "spin" : "")}<span>${esc(label)}</span></div><b>${esc(value.text)}</b></div>`;
  }

  /** Bar on a temperature scale, with a mark for the target. */
  bar(celsius, target, low, high) {
    const at = (value) => clamp(((value - low) / (high - low)) * 100, 0, 100).toFixed(1);
    return `<div class="bar"><div class="bar-fill" style="width:${celsius === null ? 0 : at(celsius)}%;background:${temperatureColor(celsius)}"></div>${target === null ? "" : `<div class="mark" style="left:${at(target)}%"></div>`}</div>`;
  }
}

// ---------------------------------------------------------------------------
// System card: the whole heating system
// ---------------------------------------------------------------------------

class HargassnerSystemCard extends HargassnerBaseCard {
  static get editorSchema() {
    return [...super.editorSchema, SILO_FIELD];
  }

  getCardSize() {
    return 9;
  }

  layoutOf(width) {
    return width >= 620 ? "wide" : "narrow";
  }

  /**
   * Pipes in the colour of their water: [path, °C, flow]. The surface-coloured line below
   * them interrupts the pipes drawn before, so crossings are easy to read.
   */
  pipes(list) {
    const halo = list.map(([path]) => `<path class="halo" d="${path}"/>`).join("");
    const water = list
      .map(([path, celsius, flow]) => {
        // Without a probe the pipe is grey; dotted means: there is a value, but it is unknown.
        const unknown = celsius === null || flow === "unknown";
        return `<path class="water${unknown ? " unknown" : ""}" d="${path}" style="stroke:${temperatureColor(celsius)}"/><path class="flow${flow === "on" ? " on" : ""}" d="${path}"/>`;
      })
      .join("");
    return `<g class="pipes">${halo}${water}</g>`;
  }

  pumpSymbol(x, y, key, label, angle = 0) {
    const status = this.pump(key);
    if (!status) return "";
    const inside =
      status === "unknown"
        ? '<text y="4.5">?</text>'
        : `<g${status === "on" ? ' class="spin"' : ""}><circle r="6.5" class="clear"/><path d="M-3.6-4.6 5.2 0l-8.8 4.6z" transform="rotate(${angle})"/></g>`;
    return `<g class="pump ${status}" transform="translate(${x} ${y})"${this.more(this._keys[key], `${label}: ${this.pumpText(status)}`)}><circle class="case" r="9.5"/>${inside}</g>`;
  }

  /** Name, value and note below each other. A value without an entity is left out. */
  label(x, y, anchor, name, value, note = "") {
    const number = value.exists
      ? `<text class="${value.known ? "number" : "missing"}" x="${x}" y="${y + 17}">${esc(value.known ? value.text : this.t("unknown"))}</text>`
      : "";
    return `<g class="label" style="text-anchor:${anchor}"><text class="name" x="${x}" y="${y}">${esc(name)}</text>${number}${note ? `<text class="name" x="${x}" y="${y + (number ? 32 : 16)}">${esc(note)}</text>` : ""}</g>`;
  }

  outdoor(x, y) {
    const value = this.read("outdoor_temp");
    if (!value.exists) return "";
    return `<g transform="translate(${x} ${y})"${this.more(value.id, `${this.t("outside")}: ${value.text}`)}><rect class="clear" width="92" height="34"/><svg y="4" width="26" height="26" viewBox="0 0 24 24" class="line">${ICONS.house}</svg>${this.label(32, 13, "start", this.t("outside"), value)}</g>`;
  }

  siloDrawing(x, y) {
    const { value, share } = this.silo();
    const shape = "M2 2h80v62L50 94H34L2 64z";
    const grain = '<path class="grain" d="M0 16h84M-5 26h94M0 36h84M-5 46h94M0 56h84M-5 66h94M0 76h84M-5 86h94"/>';
    const pellets = `<path class="pellets" d="M0 6c10-6 20-5 30-2s22 2 30-2 16-2 24 2v140H0z"/>${grain}`;
    return `<g transform="translate(${x} ${y})"${this.more(value.id, `${this.t("pellets")}: ${value.text}`)}>
      <clipPath id="silo-clip"><path d="${shape}"/></clipPath>
      ${siloContent("silo-clip", shape, value, share, pellets, grain, 92)}
      <rect class="plate" x="6" y="26" width="72" height="38" rx="8"/>
      ${this.label(42, 41, "middle", this.t("pellets"), value)}
    </g>`;
  }

  /** Screw conveyor: pellets move while the boiler ignites or burns. */
  auger(path, operation) {
    return `<g class="auger"><path class="tube" d="${path}"/><path class="bore" d="${path}"/><path class="feed${operation.phase?.feed ? " on" : ""}" d="${path}"/></g>`;
  }

  boilerDrawing(x, y, operation) {
    const output = this.read("output");
    const temperature = this.read("boiler_temp");
    const flue = this.read("flue_temp");
    const shown = (value) => esc(value.known ? value.text : this.t("unknown"));
    const classes = ["boiler", !operation.known && "unknown", this.fault().level === "fault" && "fault"].filter(Boolean).join(" ");
    return `<g transform="translate(${x} ${y})" class="${classes}">
      <g class="smoke${operation.phase?.smoke ? " on" : ""}">${[0, 1, 2].map((i) => `<circle cx="${80 + i * 2}" cy="-32" r="6" style="animation-delay:${(-i * 1.2).toFixed(1)}s"/>`).join("")}</g>
      <path class="flue" d="M74 3v-30h14V3z"/>
      ${flue.exists ? `<g${this.more(flue.id, `${this.t("flue")}: ${flue.text}`)}><rect class="clear" y="-40" width="72" height="34"/>${this.label(68, -27, "end", this.t("flue"), flue)}</g>` : ""}
      <g${this.more(operation.id, `${this.t("boiler")}: ${operation.label}`)}>
        <path class="feet" d="M12 144h14v8H12zM78 144h14v8H78z"/>
        <rect class="cabinet" width="104" height="148" rx="12" fill="url(#g-cabinet)"/>
        <rect class="cabinet-edge" x=".75" y=".75" width="102.5" height="146.5" rx="11.5"/>
        <g transform="translate(52 79)">${fireWindow(operation, output.number)}</g>
      </g>
      ${temperature.exists ? `<g${this.more(temperature.id, `${this.t("boiler")}: ${temperature.text}`)}><rect class="display" x="12" y="9" width="80" height="22" rx="6"/><text class="display-text" x="52" y="25">${shown(temperature)}</text></g>` : ""}
      ${output.exists ? `<g${this.more(output.id, `${this.t("output")}: ${output.text}`)}><rect class="clear" x="6" y="123" width="92" height="22"/><text class="cabinet-text" x="52" y="139">${output.known ? shown(output) : `${esc(this.t("output"))} ?`}</text></g>` : ""}
      <rect class="alarm" x="-4" y="-4" width="112" height="156" rx="16"/>
    </g>`;
  }

  bufferDrawing(x, y, width, height) {
    const [top, middle, bottom] = ["buffer_temp_top", "buffer_temp_mid", "buffer_temp_bot"].map((key) => this.read(key));
    const fill = this.read("buffer_fill");
    const center = x + width / 2;
    const half = y + height / 2;
    const shape = `x="${x}" y="${y}" width="${width}" height="${height}" rx="18"`;
    const text = (value, at) => `<text class="${value.known ? "tank-number" : "tank-missing"}" x="${center}" y="${at}">${esc(value.known ? value.text : this.t("unknown"))}</text>`;
    const probe = (value, name, at) =>
      value.exists ? `<g${this.more(value.id, `${this.t("buffer")} ${this.t(name)}: ${value.text}`)}><rect class="clear" x="${x}" y="${at - 17}" width="${width}" height="24"/>${text(value, at)}</g>` : "";
    return `<g>
      ${tankColors("tank-buffer", [top, middle, bottom].map((value) => this.celsius(value)))}
      <clipPath id="buffer-clip"><rect ${shape}/></clipPath>
      <rect ${shape} fill="url(#tank-buffer)"/>
      <g clip-path="url(#buffer-clip)">${this.pump("buffer_pump") === "on" ? waves(x, width, [y + 36, y + height - 46]) : ""}</g>
      <rect class="tank-edge" ${shape}/>
      ${probe(top, "top", y + 24)}
      ${probe(middle, "middle", fill.exists ? half - 18 : half + 5)}
      ${fill.exists ? `<g${this.more(fill.id, `${this.t("buffer")} ${this.t("fill")}: ${fill.text}`)}><rect class="clear" x="${x}" y="${half - 8}" width="${width}" height="34"/><text class="tank-name" x="${center}" y="${half + 4}">${esc(this.t("fill"))}</text>${text(fill, half + 20)}</g>` : ""}
      ${probe(bottom, "bottom", y + height - 13)}
      <text class="below" x="${center}" y="${y + height + 15}">${esc(this.t("buffer"))}</text>
    </g>`;
  }

  /** Hot water tanks and heating circuits with the values to draw them. */
  consumers() {
    const items = [];
    for (const tank of tanksOf(this._keys).slice(0, MAX_SCENE_TANKS)) {
      const pumpKey = tankKey(tank, "pump");
      const flow = this.pump(pumpKey);
      const note = flow ? this.t({ on: "dhw_on", off: "dhw_off" }[flow] || "pump_short_unknown") : "";
      items.push({ name: this.tankName(tank, "dhw"), value: this.read(tankKey(tank, "temp")), flow, note, pumpKey, tank: true, height: 78, hot: 18, cold: 56 });
    }
    for (const circuit of circuitsOf(this._keys).slice(0, MAX_SCENE_CIRCUITS)) {
      const pumpKey = circuitKey(circuit, "pump");
      const flow = this.pump(pumpKey);
      const note = flow ? this.t({ on: "pump_on", off: "pump_off" }[flow] || "pump_short_unknown") : "";
      items.push({ name: this.t("circuit", { circuit }), value: this.read(circuitKey(circuit, "flow_temp")), flow, note, pumpKey, height: 62, hot: 24, cold: 41 });
    }
    return items;
  }

  consumerDrawing(item, y, at) {
    const celsius = this.celsius(item.value);
    const left = at.textX < at.iconX;
    const start = left ? at.textX : at.iconX;
    const end = left ? at.iconX + 44 : at.textX + 74;
    const drawing = item.tank
      ? `<g transform="translate(${at.iconX + 3} ${y + 6})"><rect width="38" height="62" rx="11" style="fill:${temperatureColor(celsius)}" class="body"/><path class="sign" transform="translate(7 18)" d="${DROP}"/><rect class="tank-edge" width="38" height="62" rx="11"/></g>`
      : `<g transform="translate(${at.iconX} ${y + 14})">${radiator(celsius, item.flow)}</g>`;
    const id = item.value.id || this._keys[item.pumpKey];
    return `<g${this.more(id, `${item.name}: ${item.value.exists ? item.value.text : item.note}`)}><rect class="clear" x="${start}" y="${y}" width="${end - start}" height="${item.height - 4}"/>${drawing}${this.label(at.textX, y + item.height / 2 - 11, "start", item.name, item.value, item.note)}</g>${this.pumpSymbol(at.pumpX, y + item.hot, item.pumpKey, item.name, left ? 180 : 0)}`;
  }

  scene() {
    const wide = this.layoutOf(this._width) === "wide";
    const operation = this.operation();
    const hasSilo = this.has("pellet_silo");
    const hasBuffer = this.has("buffer_temp_top", "buffer_temp_mid", "buffer_temp_bot", "buffer_fill");
    const items = this.consumers();
    const itemsHeight = items.reduce((sum, item) => sum + item.height, 0);

    const temperature = (key) => this.celsius(this.read(key));
    const boilerHot = temperature("boiler_temp");
    const boilerCold = temperature("return_temp");
    const supply = hasBuffer ? temperature("buffer_temp_top") : boilerHot;
    const back = hasBuffer ? temperature("buffer_temp_bot") : boilerCold;
    const charging = this.pump("buffer_pump");
    const flows = items.map((item) => item.flow);
    // Water runs in the shared pipes as soon as one pump runs.
    const draw = ["on", "unknown"].find((status) => flows.includes(status)) || "off";

    const cold = [];
    const hot = [];
    const front = [];
    /** Height for the return pipe near ``y``, away from the hot pipes that end where it crosses. */
    const free = (y, top) => {
      const hotYs = [];
      items.reduce((itemY, item) => (hotYs.push(itemY + item.hot), itemY + item.height), top);
      return [0, 6, -6, 12, -12, 18, -18].map((offset) => y + offset).find((at) => hotYs.every((hotY) => Math.abs(at - hotY) >= 12)) ?? y;
    };
    /** Draws the consumers below each other and connects them to the two vertical pipes. */
    const connect = (top, at, supplyY, supplyPath, returnY, returnPath) => {
      const port = at.textX < at.iconX ? at.iconX + 43 : at.iconX + 1;
      const hotYs = [];
      const coldYs = [];
      let y = top;
      for (const item of items) {
        const celsius = this.celsius(item.value);
        hotYs.push(y + item.hot);
        coldYs.push(y + item.cold);
        hot.push([`M${at.hotX} ${y + item.hot}H${port}`, item.tank ? supply : celsius, item.flow]);
        cold.push([`M${port} ${y + item.cold}H${at.coldX}`, back, item.flow]);
        front.push(this.consumerDrawing(item, y, at));
        y += item.height;
      }
      hot.unshift([`M${at.hotX} ${Math.min(supplyY, ...hotYs)}V${Math.max(supplyY, ...hotYs)}`, supply], [supplyPath(hotYs.at(-1)), supply, draw]);
      cold.unshift([`M${at.coldX} ${Math.min(returnY, ...coldYs)}V${Math.max(returnY, ...coldYs)}`, back], [returnPath(coldYs[0]), back, draw]);
    };

    let left = 0;
    let width = 320;
    let height;
    if (wide) {
      height = Math.max(298, itemsHeight + 40);
      const ground = height - 14;
      const boilerY = ground - 152;
      const boilerX = hasSilo ? 142 : 8;
      const hotPort = boilerY + 40;
      const coldPort = boilerY + 124;
      width = boilerX + 104;
      if (hasSilo) front.push(this.auger(`M50 ${boilerY + 98}V${boilerY + 130}H${boilerX}`, operation), this.siloDrawing(8, boilerY + 4));
      front.push(this.boilerDrawing(boilerX, boilerY, operation));
      if (hasBuffer) {
        const bufferX = width + 66;
        hot.push([`M${width} ${hotPort}H${bufferX}`, boilerHot, charging]);
        cold.push([`M${bufferX} ${coldPort}H${width}`, boilerCold, charging]);
        front.push(this.bufferDrawing(bufferX, 34, 80, ground - 52), this.pumpSymbol(width + 33, coldPort, "buffer_pump", this.t("buffer_pump"), 180));
        width = bufferX + 80;
      }
      if (items.length) {
        const from = width;
        const hotX = from + (hasBuffer ? 22 : 62);
        const at = { hotX, coldX: hotX + 14, pumpX: hotX + 33, iconX: hotX + 47, textX: hotX + 99 };
        const supplyY = hasBuffer ? 60 : hotPort;
        const top = (height - itemsHeight) / 2;
        const returnY = hasBuffer ? free(ground - 44, top) : coldPort;
        connect(top, at, supplyY, (end) => `M${from} ${supplyY}H${hotX}V${end}`, returnY, (start) => `M${at.coldX} ${start}V${returnY}H${from}`);
        if (!hasBuffer) front.push(this.pumpSymbol(from + 26, coldPort, "buffer_pump", this.t("buffer_pump"), 180));
        width = at.textX + 76;
      }
      width += 6;
    } else {
      const boilerX = 182;
      const boilerY = 46;
      const bottom = boilerY + 148;
      const top = 214;
      const bufferY = 240;
      const bufferHeight = clamp(top + itemsHeight - 20 - bufferY, 136, 220);
      const at = { hotX: 170, coldX: 156, pumpX: 139, iconX: 82, textX: 5 };
      height = bottom + 12;
      if (hasSilo) front.push(this.auger(`M50 153V${boilerY + 130}H${boilerX}`, operation), this.siloDrawing(8, 58));
      front.push(this.boilerDrawing(boilerX, boilerY, operation));
      if (hasBuffer) {
        const returnY = free(bufferY + bufferHeight - 30, top);
        const supplyY = bufferY + 28;
        height = bufferY + bufferHeight + 22;
        hot.push([`M234 ${bottom}V${bufferY}`, boilerHot, charging]);
        cold.push([`M274 ${returnY}H302V${boilerY + 124}H${boilerX + 104}`, boilerCold, charging]);
        front.push(this.bufferDrawing(194, bufferY, 80, bufferHeight), this.pumpSymbol(302, 226, "buffer_pump", this.t("buffer_pump"), -90));
        if (items.length) connect(top, at, supplyY, (end) => `M194 ${supplyY}H170V${end}`, returnY, (start) => `M156 ${start}V${returnY}H194`);
      } else if (items.length) {
        const lastCold = top + itemsHeight - items.at(-1).height + items.at(-1).cold;
        const firstHot = top + items[0].hot;
        connect(top, at, firstHot, (end) => `M222 ${bottom}V${firstHot}H170V${end}`, lastCold, (start) => `M156 ${start}V${lastCold}H262V${bottom}`);
        front.push(this.pumpSymbol(262, top + 22, "buffer_pump", this.t("buffer_pump"), -90));
      }
      if (items.length) height = Math.max(height, top + itemsHeight + 2);
      // Nothing to the left of the boiler: cut the empty space.
      if (!hasSilo && !items.length && !this.has("outdoor_temp")) [left, width] = [148, 172];
    }
    front.push(this.outdoor(8, 8));
    const layout = wide ? "wide" : "narrow";
    return `<svg class="scene" data-key="${layout}" viewBox="${left} 0 ${width} ${height}" role="group" aria-label="${esc(this.t("system"))}" style="max-width:${Math.round(width * (wide ? 1.35 : 1.25))}px">${FIRE_DEFS}${this.pipes(cold)}${this.pipes(hot)}<g>${front.join("")}</g></svg>`;
  }

  pills() {
    const pills = [];
    const { level, id } = this.fault();
    if (level === "none" || level === "unknown") {
      const text = this.t(`fault_${level}`);
      pills.push(`<div class="pill ${level === "none" ? "ok" : "unknown"}"${this.more(id, text)}>${icon(level === "none" ? "check" : "question")}${esc(text)}</div>`);
    }
    const moreTanks = tanksOf(this._keys).length - MAX_SCENE_TANKS;
    if (moreTanks > 0) pills.push(`<div class="pill">${icon("tank")}+${moreTanks} ${esc(this.t("dhw"))}</div>`);
    const more = circuitsOf(this._keys).length - MAX_SCENE_CIRCUITS;
    if (more > 0) pills.push(`<div class="pill">${icon("radiator")}+${more} ${esc(this.t("circuits"))}</div>`);
    return pills.join("");
  }

  body(deviceId) {
    return `
      ${this.header("flame", deviceName(this._hass, deviceId), this.stateLine(this.operation()), this.changedBadge())}
      <div>${this.banner()}</div>
      ${this.scene()}
      <div class="pills">${this.pills()}</div>`;
  }

  static styles = `
    .scene { width: 100%; height: auto; margin: 14px auto 0; overflow: visible; }
    .line { fill: none; stroke: var(--secondary-text-color); stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
    .scene .name, .scene .below { font-size: 12px; fill: var(--secondary-text-color); }
    .scene .below { text-anchor: middle; }
    .scene .number { font-size: 15.5px; font-weight: 600; }
    .scene .missing { font-size: 12.5px; font-style: italic; fill: var(--hg-unknown); }
    .pipes path { fill: none; stroke-linejoin: round; }
    .halo { stroke: var(--hg-surface); stroke-width: 11; }
    .water { stroke-width: 6; stroke-linecap: round; transition: stroke 1.5s; }
    .water.unknown { stroke-dasharray: .1 9; }
    .flow { stroke: #fff; stroke-width: 2.6; stroke-linecap: round; stroke-dasharray: 3 11; opacity: 0; transition: opacity .6s; }
    .flow.on { opacity: .92; animation: hg-flow .9s linear infinite; }
    .pump .case { fill: var(--hg-surface); stroke: var(--hg-unknown); stroke-width: 2; }
    .pump path { fill: var(--hg-unknown); }
    .pump.on .case { stroke: var(--hg-green); }
    .pump.on path { fill: var(--hg-green); }
    .pump.unknown .case { stroke-dasharray: 3 3; }
    .pump text { font-size: 13px; font-weight: 600; text-anchor: middle; fill: var(--hg-unknown); }
    .plate { fill: var(--hg-surface); opacity: .88; }
    .auger path { fill: none; stroke-linejoin: round; }
    .tube { stroke: #7b858f; stroke-width: 15; }
    .bore { stroke: #454d55; stroke-width: 10; }
    .feed { stroke: #d9a15f; stroke-width: 5; stroke-linecap: round; stroke-dasharray: 4 7; opacity: .35; }
    .feed.on { opacity: 1; animation: hg-feed 1.1s linear infinite; }
    .flue { fill: #7b858f; }
    .feet { fill: #2c3238; }
    .cabinet-edge { fill: none; stroke: rgba(255,255,255,.16); stroke-width: 1.5; }
    .boiler.unknown .cabinet { opacity: .62; }
    .smoke { opacity: 0; transition: opacity 1s; }
    .smoke.on { opacity: 1; }
    .smoke circle { fill: var(--secondary-text-color); opacity: .16; transform-box: fill-box; transform-origin: center; }
    .smoke.on circle { animation: hg-smoke 3.6s ease-out infinite; }
    .display { fill: #12181d; stroke: rgba(255,255,255,.18); }
    .scene .display-text { fill: #9fe3c0; font-size: 14.5px; font-weight: 600; text-anchor: middle; }
    .scene .cabinet-text { fill: #f1f3f5; font-size: 14px; font-weight: 600; text-anchor: middle; }
    .alarm { fill: none; stroke: var(--hg-red); stroke-width: 3; opacity: 0; pointer-events: none; }
    .fault .alarm { opacity: 1; animation: hg-ember 1.4s ease-in-out infinite; }
  `;
}

// ---------------------------------------------------------------------------
// Boiler card: fire, output, stage and temperatures
// ---------------------------------------------------------------------------

const RING = 2 * Math.PI * 44;

class HargassnerBoilerCard extends HargassnerBaseCard {
  ring() {
    const output = this.read("output");
    if (!output.exists) return "";
    const share = clamp((output.number ?? 0) / 100, 0, 1);
    return `<svg class="ring" viewBox="0 0 120 120"${this.more(output.id, `${this.t("output")}: ${output.text}`)}>
      <circle class="track${output.known ? "" : " unknown"}" cx="60" cy="60" r="44"/>
      <circle class="arc" cx="60" cy="60" r="44" style="stroke-dasharray:${(share * RING).toFixed(1)} 400;opacity:${share > 0 ? 1 : 0}"/>
      <text class="${output.known ? "big" : "missing"}" x="60" y="64">${esc(output.known ? output.text : this.t("unknown"))}</text>
      <text class="caption" x="60" y="80">${esc(this.t("output"))}</text>
    </svg>`;
  }

  stages(operation) {
    const steps = STAGES.map((stage) => {
      const active = operation.phase?.stage === stage;
      return `<li${active ? ' class="active" aria-current="step"' : ""}><i></i><span>${esc(this.t(`stage_${stage}`))}</span></li>`;
    });
    return `<ol class="stages${operation.known ? "" : " unknown"}">${steps.join("")}</ol>`;
  }

  scale() {
    const value = this.read("boiler_temp");
    if (!value.exists) return "";
    const target = this.target("boiler_setpoint");
    return `<div class="scale">
      <div class="scale-head"${this.more(value.id, `${this.t("boiler")}: ${value.text}`)}><span>${esc(this.t("boiler"))}</span><b class="value${value.known ? "" : " none"}">${esc(value.text)}</b></div>
      ${this.bar(this.celsius(value), target.celsius, 20, 90)}
      ${target.exists ? `<div class="scale-foot"${this.more(target.id, `${this.t("target")}: ${target.text}`)}>${esc(this.t("target"))}: ${esc(target.text)}</div>` : ""}
    </div>`;
  }

  body() {
    const operation = this.operation();
    const tiles = [
      this.tile("flue_temp", "flue", this.t("flue")),
      this.tile("combustion_temp", "chamber", this.t("combustion")),
      this.tile("return_temp", "return", this.t("return")),
      this.tile("o2", "oxygen", this.t("o2")),
      this.tile("draft_fan", "fan", this.t("draft"), this.read("draft_fan").number > 0),
    ].join("");
    return `
      ${this.header("flame", this.t("boiler"), this.stateLine(operation))}
      <div>${this.banner()}</div>
      <div class="hero">
        <svg class="chamber" viewBox="-44 -44 88 88"${this.more(operation.id, operation.label)}>${FIRE_DEFS}${fireWindow(operation, this.read("output").number)}</svg>
        ${this.ring()}
      </div>
      ${this.stages(operation)}
      ${this.scale()}
      ${tiles ? `<div class="tiles">${tiles}</div>` : ""}`;
  }

  static styles = `
    .hero { display: flex; align-items: center; justify-content: center; gap: 18px; margin: 16px 0 4px; }
    .hero svg { flex: 0 1 150px; min-width: 0; max-width: 150px; }
    .hero .chamber svg { max-width: none; }
    .ring circle { fill: none; stroke-width: 11; }
    .track { stroke: var(--hg-line); }
    .track.unknown { stroke-dasharray: 3 8; }
    .arc { stroke: var(--hg-ember); stroke-linecap: round; transform: rotate(-90deg); transform-origin: 60px 60px; transition: stroke-dasharray 1.2s ease-out, opacity .4s; }
    .ring text { text-anchor: middle; }
    .ring .big { font-size: 21px; font-weight: 600; }
    .ring .missing { font-size: 14px; font-style: italic; fill: var(--hg-unknown); }
    .ring .caption { font-size: 12px; fill: var(--secondary-text-color); }
    .stages { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); margin: 14px 0 0; padding: 0; list-style: none; }
    .stages li { position: relative; text-align: center; font-size: .76rem; color: var(--secondary-text-color); }
    .stages li::before { content: ""; position: absolute; top: 6px; left: -50%; width: 100%; height: 2px; background: var(--hg-line); }
    .stages li:first-child::before { display: none; }
    .stages i { position: relative; z-index: 1; display: block; width: 14px; height: 14px; margin: 0 auto 5px; border-radius: 50%; box-sizing: border-box; border: 2px solid var(--secondary-text-color); background: var(--hg-surface); }
    .stages .active { color: var(--primary-text-color); font-weight: 600; }
    .stages .active i { border-color: var(--hg-ember); background: var(--hg-ember); animation: hg-stage 2s ease-out infinite; }
    .stages.unknown i { border-style: dashed; }
    @keyframes hg-stage { 0% { box-shadow: 0 0 0 0 color-mix(in srgb, var(--hg-ember) 55%, transparent); } 75%, 100% { box-shadow: 0 0 0 9px transparent; } }
    .scale { margin-top: 18px; }
    .scale-head { display: flex; align-items: baseline; justify-content: space-between; gap: 10px; font-size: .9rem; color: var(--secondary-text-color); }
    .scale-head .value { font-size: 1.1rem; font-weight: 600; color: var(--primary-text-color); }
    .scale-head .value.none { color: var(--hg-unknown); font-size: .95rem; font-weight: 500; }
    .scale-foot { display: inline-block; font-size: .8rem; color: var(--secondary-text-color); }
  `;
}

// ---------------------------------------------------------------------------
// Storage card: buffer and hot water tank
// ---------------------------------------------------------------------------

class HargassnerStorageCard extends HargassnerBaseCard {
  /** Tank with the values of its probes: [name, value], from top to bottom. */
  tank(id, probes, pump, sign = "") {
    const shape = 'x="6" y="4" width="98" height="162" rx="24"';
    const values = probes.map(([name, value], index) => {
      if (!value.exists) return "";
      const y = probes.length === 1 ? 100 : 34 + index * 54;
      return `<g${this.more(value.id, `${name ? `${name}: ` : ""}${value.text}`)}><rect class="clear" x="6" y="${y - 20}" width="98" height="36"/><text class="${value.known ? "tank-number" : "tank-missing"}" x="55" y="${y}">${esc(value.known ? value.text : this.t("unknown"))}</text>${name ? `<text class="tank-name" x="55" y="${y + 13}">${esc(name)}</text>` : ""}</g>`;
    });
    return `<svg class="tank" viewBox="0 0 110 176">
      ${tankColors(`tank-${id}`, probes.map(([, value]) => this.celsius(value)))}
      <clipPath id="clip-${id}"><rect ${shape}/></clipPath>
      <path class="legs" d="M26 160v12M84 160v12"/>
      <rect ${shape} fill="url(#tank-${id})"/>
      <g clip-path="url(#clip-${id})">${pump === "on" ? waves(6, 98, [60, 114]) : ""}</g>
      <rect class="tank-edge" ${shape}/>
      ${sign}${values.join("")}
    </svg>`;
  }

  fact(value, label) {
    if (!value.exists) return "";
    return `<div class="fact"${this.more(value.id, `${label}: ${value.text}`)}><span>${esc(label)}</span><b class="value${value.known ? "" : " none"}">${esc(value.text)}</b></div>`;
  }

  pumpFact(key, label) {
    const status = this.pump(key);
    if (!status) return "";
    const text = this.pumpText(status);
    return `<div class="fact"${this.more(this._keys[key], `${label}: ${text}`)}><span>${esc(label)}</span><b class="pump-state ${status}">${icon(status === "unknown" ? "question" : "pump", status === "on" ? "spin" : "")}${esc(text)}</b></div>`;
  }

  body() {
    const header = this.header("tank", this.t("storage"));
    const columns = [];
    if (this.has("buffer_temp_top", "buffer_temp_mid", "buffer_temp_bot", "buffer_fill")) {
      const probes = [["top", "buffer_temp_top"], ["middle", "buffer_temp_mid"], ["bottom", "buffer_temp_bot"]].map(([name, key]) => [this.t(name), this.read(key)]);
      const fill = this.read("buffer_fill");
      const meter = `<div class="meter${fill.number === null ? " unknown" : ""}"><div style="width:${clamp(fill.number ?? 0, 0, 100)}%"></div></div>`;
      columns.push(`<section data-key="buffer"><h3>${esc(this.t("storage_buffer"))}</h3>${this.tank("buffer", probes, this.pump("buffer_pump"))}${this.fact(fill, this.t("fill"))}${fill.exists ? meter : ""}${this.fact(this.target("buffer_setpoint"), this.t("target"))}${this.pumpFact("buffer_pump", this.t("buffer_pump"))}</section>`);
    }
    for (const tank of tanksOf(this._keys)) {
      const pumpKey = tankKey(tank, "pump");
      const id = `dhw${tank}`;
      const sign = `<path class="sign" transform="translate(37 28) scale(1.5)" d="${DROP}"/>`;
      columns.push(`<section data-key="${id}"><h3>${esc(this.tankName(tank, "storage_dhw"))}</h3>${this.tank(id, [["", this.read(tankKey(tank, "temp"))]], this.pump(pumpKey), sign)}${this.pumpFact(pumpKey, this.t("dhw_pump"))}</section>`);
    }
    return `${header}${columns.length ? `<div class="columns">${columns.join("")}</div>` : this.message("tank", this.t("no_storage"))}`;
  }

  static styles = `
    .columns { display: flex; flex-wrap: wrap; justify-content: center; gap: 18px; margin-top: 14px; }
    section { flex: 1 1 116px; min-width: 0; max-width: 260px; }
    h3 { margin: 0 0 8px; text-align: center; font-size: .9rem; font-weight: 600; color: var(--secondary-text-color); overflow-wrap: break-word; }
    .tank { width: 100%; max-width: 132px; margin: 0 auto 10px; }
    .tank .tank-number { font-size: 17px; }
    .legs { stroke: var(--secondary-text-color); stroke-width: 6; stroke-linecap: round; opacity: .55; }
    .fact { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 8px; padding: 6px 0; font-size: .84rem; border-top: 1px solid var(--hg-line); }
    .tank + .fact, .meter + .fact { border-top: 0; }
    .fact span { color: var(--secondary-text-color); hyphens: manual; }
    .fact b { font-size: .92rem; font-weight: 600; }
    .fact .value.none { font-size: .86rem; font-weight: 500; }
    .pump-state { display: inline-flex; align-items: center; gap: 5px; }
    .pump-state .icon { width: 18px; height: 18px; }
    .pump-state.on .icon { color: var(--hg-green); }
    .fact .off, .fact .unknown { font-weight: 500; color: var(--secondary-text-color); }
    .meter { height: 8px; margin: 0 0 4px; border-radius: 999px; overflow: hidden; background: var(--hg-line); }
    .meter.unknown { background: repeating-linear-gradient(135deg, var(--hg-line) 0 5px, transparent 5px 10px); }
    .meter div { height: 100%; border-radius: 999px; background: var(--hg-ember); transition: width 1.2s ease-out; }
  `;
}

// ---------------------------------------------------------------------------
// Circuits card
// ---------------------------------------------------------------------------

class HargassnerCircuitsCard extends HargassnerBaseCard {
  reading(value, name, label) {
    if (!value.exists) return "";
    return `<div class="reading"${this.more(value.id, `${name}, ${label}: ${value.text}`)}><span>${esc(label)}</span><b class="value${value.known ? "" : " none"}">${esc(value.text)}</b></div>`;
  }

  circuit(circuit) {
    const key = (part) => circuitKey(circuit, part);
    const name = this.t("circuit", { circuit });
    const flow = this.read(key("flow_temp"));
    const target = this.target(key("flow_setpoint"));
    const status = this.pump(key("pump"));
    const celsius = this.celsius(flow);
    const pumpText = status && this.pumpText(status);
    const chip = status
      ? `<span class="chip ${status}"${this.more(this._keys[key("pump")], `${name}: ${pumpText}`)}>${icon(status === "unknown" ? "question" : "pump", status === "on" ? "spin" : "")}${esc(pumpText)}</span>`
      : "";
    const room = `${this.reading(this.read(key("room_temp")), name, this.t("room"))}${this.reading(this.target(key("room_setpoint")), `${name} ${this.t("room")}`, this.t("target"))}`;
    return `<section data-key="${circuit}">
      <svg class="art" viewBox="-4 -16 52 54" aria-hidden="true">${radiator(celsius, status)}</svg>
      <div class="info">
        <div class="head"><b>${esc(name)}</b>${chip}</div>
        <div class="readings">${this.reading(flow, name, this.t("flow"))}${this.reading(target, name, this.t("target"))}</div>
        ${flow.exists ? this.bar(celsius, target.celsius, 15, 65) : ""}
        ${room ? `<div class="readings">${room}</div>` : ""}
      </div>
    </section>`;
  }

  body() {
    const circuits = circuitsOf(this._keys);
    const tiles = `${this.tile("outdoor_temp", "house", this.t("outside"))}${this.tile("outdoor_temp_avg", "average", this.t("outside_avg"))}`;
    return `
      ${this.header("radiator", this.t("circuits"))}
      ${tiles ? `<div class="tiles">${tiles}</div>` : ""}
      ${circuits.length ? `<div class="list">${circuits.map((circuit) => this.circuit(circuit)).join("")}</div>` : this.message("radiator", this.t("no_circuits"))}`;
  }

  static styles = `
    .list { margin-top: 6px; }
    section { display: flex; align-items: center; gap: 14px; padding: 14px 0; border-top: 1px solid var(--hg-line); }
    section:first-child { border-top: 0; }
    section:last-child { padding-bottom: 2px; }
    .art { flex: 0 0 74px; width: 74px; }
    .info { flex: 1; min-width: 0; }
    .head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 4px 8px; }
    .chip { display: inline-flex; align-items: center; gap: 5px; padding: 3px 10px 3px 6px; border-radius: 999px; font-size: .8rem; background: var(--hg-soft); color: var(--secondary-text-color); }
    .chip .icon { width: 17px; height: 17px; }
    .chip.on { color: var(--primary-text-color); background: color-mix(in srgb, var(--hg-green) 16%, transparent); }
    .chip.on .icon { color: var(--hg-green); }
    .readings { display: flex; flex-wrap: wrap; gap: 4px 22px; margin-top: 8px; }
    .reading span { display: block; font-size: .76rem; color: var(--secondary-text-color); }
    .reading .value { font-size: 1.05rem; font-weight: 600; }
    .reading .value.none { font-size: .9rem; font-weight: 500; }
  `;
}

// ---------------------------------------------------------------------------
// Pellets card: stock and consumption
// ---------------------------------------------------------------------------

class HargassnerPelletsCard extends HargassnerBaseCard {
  static get editorSchema() {
    return [...super.editorSchema, SILO_FIELD];
  }

  amount(value, unit) {
    return `${this.number(value, unit === "t" ? 2 : 0)}\u00a0${unit}`;
  }

  /** Consumption of the last days; null while loading, undefined without a counter. */
  consumption() {
    const counter = this.read("pellet_consumption_total");
    if (!counter.exists) return undefined;
    const entry = dailyConsumption(this._hass, counter.id);
    const rows = this.load(entry);
    if (!rows) return null;
    const byDay = new Map(rows.filter((row) => Number.isFinite(row.change)).map((row) => [serverDay(this._hass, row.start), row]));
    const noon = Date.parse(`${serverDay(this._hass, Date.now())}T12:00:00Z`);
    const days = [7, 6, 5, 4, 3, 2, 1, 0].map((back) => {
      const date = new Date(noon - back * DAY);
      const row = byDay.get(date.toISOString().slice(0, 10));
      // A day without statistics is unknown, not a day without consumption.
      return { date, today: back === 0, value: row ? Math.max(0, row.change) : null };
    });
    // The statistics end with the last full hour; the counter knows the rest of today.
    const last = rows.at(-1);
    if (counter.number !== null && Number.isFinite(last?.state) && (days[7].value !== null || days[6].value !== null)) {
      days[7].value = (days[7].value ?? 0) + Math.max(0, counter.number - last.state);
    }
    const full = days.filter((day) => !day.today && day.value !== null);
    return {
      id: counter.id,
      unit: counter.unit || last?.unit || "",
      days: days.slice(1),
      empty: days.every((day) => day.value === null),
      failed: entry.failed,
      count: full.length,
      average: full.length ? full.reduce((sum, day) => sum + day.value, 0) / full.length : null,
    };
  }

  week(consumption) {
    if (consumption === undefined) return "";
    const title = (unit) => `<div class="section-title">${esc(this.t("week"))}${unit ? ` (${esc(unit)})` : ""}</div>`;
    if (consumption === null || consumption.empty) {
      const note = consumption === null ? "loading" : consumption.failed ? "statistics_failed" : "no_statistics";
      return `${title()}<div class="note">${esc(this.t(note))}</div>`;
    }
    const { days, unit, id } = consumption;
    const highest = Math.max(...days.map((day) => day.value ?? 0)) || 1;
    const weekday = new Intl.DateTimeFormat(localeOf(this._hass), { weekday: "short", timeZone: "UTC" });
    const full = new Intl.DateTimeFormat(localeOf(this._hass), { weekday: "long", day: "numeric", month: "long", timeZone: "UTC" });
    const bars = days.map(({ date, today, value }, index) => {
      const text = value === null ? this.t("no_data") : this.amount(value, unit);
      const height = (((value ?? 0) / highest) * 100).toFixed(1);
      return `<li${today ? ' class="today"' : ""} title="${esc(`${full.format(date)}: ${text}`)}"><div class="column${value === null ? " none" : ""}"><div style="height:${height}%;animation-delay:${index * 60}ms"></div></div><span>${esc(today ? this.t("today") : weekday.format(date))}</span><b>${value === null ? "–" : esc(this.number(value, unit === "t" ? 2 : 0))}</b></li>`;
    });
    return `${title(unit)}<ul class="week"${this.more(id, this.t("week"))}>${bars.join("")}</ul>`;
  }

  stock() {
    const { value, share, reference, fixed, loading } = this.silo();
    if (!value.exists) return "";
    const shape = "M6 4h98v66L64 108H46L6 70z";
    let hint = "";
    if (share !== null) {
      hint = this.t(fixed ? "of_capacity" : "of_highest", { percent: this.number(share * 100), value: this.amount(reference, value.unit) });
    } else if (value.known && !loading) {
      hint = this.t("level_unknown");
    }
    const grain = '<path class="grain" d="M6 20h100M0 31h110M6 42h100M0 53h110M6 64h100M0 75h110M6 86h100M0 97h110M6 108h100"/>';
    const pellets = `<path class="pellets" d="M4 8c14-7 24-5 36-2s26 2 36-2 20-1 30 2v150H4z"/>${grain}`;
    const feeding = this.operation().phase?.feed ? " on" : "";
    const falling = [0, 1, 2].map((i) => `<rect x="${50 + (i % 2) * 5}" y="116" width="7" height="3.5" rx="1.7" style="animation-delay:${(-i * 0.5).toFixed(1)}s"/>`).join("");
    return `<div class="stock"${this.more(value.id, `${this.t("stock")}: ${value.text}`)}>
      <svg class="silo-art" viewBox="0 0 110 136" aria-hidden="true">
        <clipPath id="clip-silo"><path d="${shape}"/></clipPath>
        ${siloContent("clip-silo", shape, value, share, pellets, grain, 104)}
        <g class="falling${feeding}">${falling}</g>
        <text class="unknown-mark" x="55" y="66">${value.known ? "" : "?"}</text>
      </svg>
      <div class="stock-text"><span>${esc(this.t("stock"))}</span><b class="value${value.known ? "" : " none"}">${esc(value.text)}</b>${hint ? `<small>${esc(hint)}</small>` : ""}${share !== null && share < LOW_STOCK ? `<div class="pill low">${icon("alert")}${esc(this.t("stock_low"))}</div>` : ""}</div>
    </div>`;
  }

  /** Average per day and how long the stock lasts; only with enough days to say so. */
  estimates(consumption) {
    if (!consumption || consumption.count < 3) return "";
    const { average, count, unit } = consumption;
    const tile = (name, label, text, hint) => `<div class="tile" data-key="${name}" title="${esc(hint)}"><div class="name">${icon(name)}<span>${esc(label)}</span></div><b>${esc(text)}</b></div>`;
    const silo = this.read("pellet_silo");
    const lasts = silo.number !== null && silo.unit === unit && average > 0 ? Math.round(silo.number / average) : null;
    return `${tile("average", this.t("average"), this.amount(average, unit), this.t("average_hint", { days: count }))}${lasts === null ? "" : tile("calendar", this.t("lasts"), this.t("days", { days: this.number(lasts) }), this.t("lasts_hint", { days: count }))}`;
  }

  body() {
    const header = this.header("silo", this.t("pellets"));
    if (!this.has("pellet_silo", "pellet_consumption_total", "pellet_energy_total")) return `${header}${this.message("silo", this.t("no_pellets"))}`;
    const consumption = this.consumption();
    const tiles = `${this.estimates(consumption)}${this.tile("pellet_consumption_total", "sum", this.t("burnt"))}${this.tile("pellet_energy_total", "bolt", this.t("energy"))}`;
    return `${header}<div>${this.stock()}</div><div>${this.week(consumption)}</div>${tiles ? `<div class="tiles">${tiles}</div>` : ""}`;
  }

  static styles = `
    .stock { display: flex; align-items: center; gap: 16px; margin-top: 14px; }
    .silo-art { flex: 0 0 110px; width: 110px; }
    .falling rect { fill: #c98f4e; opacity: 0; }
    .falling.on rect { opacity: 1; animation: hg-fall 1.5s linear infinite; }
    .silo-art .unknown-mark { font-size: 34px; font-weight: 600; text-anchor: middle; fill: var(--hg-unknown); }
    .stock-text { min-width: 0; }
    .stock-text span { font-size: .86rem; color: var(--secondary-text-color); }
    .stock-text .value { display: block; font-size: 1.7rem; font-weight: 600; line-height: 1.2; overflow-wrap: break-word; }
    .stock-text .value.none { font-size: 1.15rem; font-weight: 500; }
    .stock-text small { display: block; margin-top: 3px; font-size: .8rem; color: var(--secondary-text-color); }
    .stock-text .pill { margin-top: 8px; }
    .note { font-size: .86rem; color: var(--secondary-text-color); }
    .week { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 6px; margin: 0; padding: 0; list-style: none; }
    .week li { text-align: center; font-size: .76rem; color: var(--secondary-text-color); }
    .column { display: flex; align-items: flex-end; justify-content: center; height: 84px; margin-bottom: 5px; border-bottom: 1px solid var(--secondary-text-color); }
    .column div { width: 62%; max-width: 30px; border-radius: 4px 4px 0 0; background: var(--hg-pellet); transform-origin: bottom; transition: height 1s ease-out; animation: hg-grow .8s cubic-bezier(.2,.8,.2,1) backwards; }
    .week li:hover .column div { filter: brightness(1.12); }
    .column.none { border-bottom-style: dashed; }
    .week span { display: block; white-space: nowrap; }
    .week b { display: block; font-size: .86rem; font-weight: 600; color: var(--primary-text-color); }
    .week .today span { font-weight: 600; color: var(--primary-text-color); }
  `;
}

// ---------------------------------------------------------------------------
// Visual editor (cards and dashboard)
// ---------------------------------------------------------------------------

const EDITOR_TEXTS = {
  en: {
    device_id: "Boiler",
    silo_capacity: "Silo capacity (optional)",
    silo_capacity_help: "For the level in the drawing. Without it, the highest level of the last 12 months counts as full.",
  },
  de: {
    device_id: "Heizung",
    silo_capacity: "Fassungsvermögen des Silos (optional)",
    silo_capacity_help: "Für die Füllhöhe in der Zeichnung. Ohne Angabe gilt der höchste Stand der letzten 12 Monate als voll.",
  },
};

class HargassnerCardEditor extends HTMLElement {
  setConfig(config) {
    this._config = { ...config };
    this._render();
  }

  set hass(hass) {
    this._hass = hass;
    this._render();
  }

  _render() {
    if (!this._hass || !this._config) return;
    if (!this._form) {
      const text = (name) => EDITOR_TEXTS[langOf(this._hass)][name];
      this._form = document.createElement("ha-form");
      this._form.computeLabel = (field) => text(field.name) ?? field.name;
      this._form.computeHelper = (field) => text(`${field.name}_help`);
      this._form.addEventListener("value-changed", (ev) => {
        ev.stopPropagation();
        const config = { ...this._config, ...ev.detail.value };
        for (const [key, value] of Object.entries(config)) {
          if (value === "" || value === undefined || value === null) delete config[key];
        }
        this._config = config;
        this.dispatchEvent(new CustomEvent("config-changed", { detail: { config }, bubbles: true, composed: true }));
      });
      this.appendChild(this._form);
    }
    this._form.hass = this._hass;
    this._form.schema = this.schema;
    this._form.data = this._config;
  }
}

// ---------------------------------------------------------------------------
// Dashboard strategy
// ---------------------------------------------------------------------------

const STORAGE_KEYS = ["buffer_temp_top", "buffer_temp_mid", "buffer_temp_bot", "buffer_fill", "buffer_setpoint", "buffer_pump", ...TANKS.flatMap((tank) => [tankKey(tank, "temp"), tankKey(tank, "pump")])];
const PELLET_KEYS = ["pellet_silo", "pellet_consumption_total", "pellet_energy_total"];
const DETAIL_GROUPS = [
  ["boiler", ["state", "error_status", "error_number", "output", "boiler_temp", "boiler_setpoint", "return_temp", "flue_temp", "combustion_temp", "o2", "draft_fan"]],
  ["storage", STORAGE_KEYS],
  ["circuits", ["outdoor_temp", "outdoor_temp_avg", ...CIRCUITS.flatMap((circuit) => Object.values(CIRCUIT_KEYS).map((part) => circuitKey(circuit, part)))]],
  ["pellets", PELLET_KEYS],
];

class HargassnerDashboardStrategy extends HTMLElement {
  static registryDependencies = ["entities", "devices"];

  /** Options of the whole dashboard, shown by "Edit dashboard". */
  static getConfigElement() {
    const editor = document.createElement("hargassner-card-editor");
    editor.schema = [SILO_FIELD];
    return editor;
  }

  /** Name and icon the dialog for new dashboards suggests. */
  static getCreateSuggestions(hass) {
    return { title: langOf(hass) === "de" ? "Heizung" : "Heating", icon: "mdi:fire" };
  }

  static async generate(config, hass) {
    const devices = boilerDevices(hass);
    if (!devices.length) {
      return { views: [{ title: translate(hass, "system"), cards: [{ type: "markdown", content: translate(hass, "no_boiler") }] }] };
    }
    const views = [];
    for (const [index, deviceId] of devices.entries()) {
      const map = await entityKeys(hass, deviceId).promise;
      const several = devices.length > 1;
      const suffix = several ? `-${index + 1}` : "";
      const name = deviceName(hass, deviceId);
      const details = translate(hass, "details");
      views.push(
        { title: name, path: `heating${suffix}`, icon: "mdi:fire", type: "sections", max_columns: 3, sections: this._overview(config, hass, deviceId, map) },
        { title: several ? `${details} · ${name}` : details, path: `details${suffix}`, icon: "mdi:format-list-bulleted", type: "sections", max_columns: 3, sections: this._details(hass, deviceId, map) },
      );
    }
    return { views };
  }

  static _rows(hass, map, keys) {
    return keys.filter((key) => map[key]).map((key) => ({ entity: map[key], name: entityName(hass, map[key]) }));
  }

  static _overview(config, hass, deviceId, map) {
    const t = (key) => translate(hass, key);
    const any = (keys) => keys.some((key) => map[key]);
    const silo = config.silo_capacity ? { silo_capacity: config.silo_capacity } : {};
    const card = (type, options = {}) => ({ type: "grid", cards: [{ type: `custom:hargassner-${type}-card`, device_id: deviceId, ...options }] });
    const graph = (options) => ({ type: "grid", cards: [{ ...options, grid_options: { columns: "full" } }] });

    const sections = [{ ...card("system", silo), column_span: 2 }, card("boiler")];
    if (any(STORAGE_KEYS)) sections.push(card("storage"));
    if (circuitsOf(map).length) sections.push(card("circuits"));
    if (any(PELLET_KEYS)) sections.push(card("pellets", silo));
    for (const [title, keys] of [
      ["temperatures", ["boiler_temp", "buffer_temp_top", "buffer_temp_bot", ...TANKS.map((tank) => tankKey(tank, "temp")), "outdoor_temp"]],
      ["operation", ["state", "error_status", "output"]],
    ]) {
      const entities = this._rows(hass, map, keys);
      if (entities.length) sections.push(graph({ type: "history-graph", title: t(title), hours_to_show: 24, entities }));
    }
    const counter = this._rows(hass, map, ["pellet_consumption_total"]);
    if (counter.length) {
      sections.push(graph({ type: "statistics-graph", title: t("consumption_30"), chart_type: "bar", period: "day", days_to_show: 30, stat_types: ["change"], hide_legend: true, entities: counter }));
    }
    return sections;
  }

  static _details(hass, deviceId, map) {
    const used = new Set();
    const groups = DETAIL_GROUPS.map(([title, keys]) => {
      const entities = this._rows(hass, map, keys);
      for (const { entity } of entities) used.add(entity);
      return [title, entities];
    });
    const rest = deviceEntities(hass, deviceId).filter((id) => !used.has(id));
    groups.push(["other", rest.map((id) => ({ entity: id, name: entityName(hass, id) }))]);
    return groups
      .filter(([, entities]) => entities.length)
      .map(([title, entities]) => ({ type: "grid", cards: [{ type: "entities", title: translate(hass, title), show_header_toggle: false, entities, grid_options: { columns: "full" } }] }));
  }
}

// ---------------------------------------------------------------------------
// Registration
// ---------------------------------------------------------------------------

const CARDS = [
  [
    "hargassner-system-card",
    HargassnerSystemCard,
    { en: "Hargassner heating system", de: "Hargassner Heizungsanlage" },
    { en: "The whole system, animated: pellets, boiler, buffer, hot water and heating circuits.", de: "Die ganze Anlage animiert: Pellets, Kessel, Puffer, Warmwasser und Heizkreise." },
    [],
  ],
  [
    "hargassner-boiler-card",
    HargassnerBoilerCard,
    { en: "Hargassner boiler", de: "Hargassner Kessel" },
    { en: "Fire, output, operating stage and temperatures.", de: "Feuer, Leistung, Betriebsphase und Temperaturen." },
    ["state", "error", "error_status", "output", "o2", "draft_fan", "boiler_temp", "boiler_setpoint", "return_temp", "flue_temp", "combustion_temp"],
  ],
  [
    "hargassner-storage-card",
    HargassnerStorageCard,
    { en: "Hargassner buffer & hot water", de: "Hargassner Puffer & Warmwasser" },
    { en: "Temperature layers of the buffer, hot water tanks and their pumps.", de: "Temperaturschichten im Puffer, Warmwasser und ihre Pumpen." },
    [...STORAGE_KEYS, "dhw_n_temp", "dhw_n_pump"],
  ],
  [
    "hargassner-circuits-card",
    HargassnerCircuitsCard,
    { en: "Hargassner heating circuits", de: "Hargassner Heizkreise" },
    { en: "Flow and room temperatures and the pump of every circuit.", de: "Vorlauf- und Raumtemperatur und die Pumpe jedes Heizkreises." },
    ["outdoor_temp", "outdoor_temp_avg", ...Object.keys(CIRCUIT_KEYS)],
  ],
  [
    "hargassner-pellets-card",
    HargassnerPelletsCard,
    { en: "Hargassner pellets", de: "Hargassner Pellets" },
    { en: "Stock in the silo and consumption of the last seven days.", de: "Vorrat im Silo und Verbrauch der letzten sieben Tage." },
    PELLET_KEYS,
  ],
];

const ELEMENTS = [
  ["hargassner-card-editor", HargassnerCardEditor],
  ["ll-strategy-dashboard-hargassner-dashboard", HargassnerDashboardStrategy],
  ...CARDS,
];

function defineElements() {
  for (const [name, element] of ELEMENTS) {
    if (!customElements.get(name)) customElements.define(name, element);
  }
}

defineElements();
// While it starts, Home Assistant replaces the registry of the browser with its own one, which
// does not know elements defined before. Whether this file is faster varies, so define them again.
customElements.whenDefined("home-assistant").then(defineElements);

const pageLanguage = (document.documentElement.lang || navigator.language || "en").toLowerCase().startsWith("de") ? "de" : "en";

window.customCards = window.customCards || [];
for (const [name, , title, description, translationKeys] of CARDS) {
  if (window.customCards.some((card) => card.type === name)) continue;
  window.customCards.push({
    type: name,
    name: title[pageLanguage],
    description: description[pageLanguage],
    preview: true,
    documentationURL: DOCS_URL,
    // Newer versions of Home Assistant offer the card for the entities it shows.
    getEntitySuggestion: (hass, entityId) => {
      const entity = hass.entities?.[entityId];
      if (entity?.platform !== DOMAIN || !entity.device_id || !translationKeys.includes(entity.translation_key)) return null;
      return { config: { type: `custom:${name}`, device_id: entity.device_id } };
    },
  });
}

// Newer versions of Home Assistant offer the dashboard in the dialog for new dashboards.
window.customStrategies = window.customStrategies || [];
if (!window.customStrategies.some((strategy) => strategy.type === "hargassner-dashboard")) {
  window.customStrategies.push({
    type: "hargassner-dashboard",
    strategyType: "dashboard",
    name: { en: "Hargassner heating", de: "Hargassner Heizung" }[pageLanguage],
    description: {
      en: "Animated dashboard of your pellet boiler, built from its entities.",
      de: "Animiertes Dashboard deiner Pelletheizung, gebaut aus ihren Entitäten.",
    }[pageLanguage],
    documentationURL: DOCS_URL,
  });
}

console.info(
  `%c HARGASSNER-NANO %c ${VERSION} `,
  "color:#fff;background:#d9541e;font-weight:700;border-radius:3px 0 0 3px",
  "color:#ff8a4c;background:#22282e;border-radius:0 3px 3px 0",
);
