// TG15 Grupo D: regla de cuatro señales, utilidades de las páginas nuevas y el núcleo de clustering de carteras de JS
// contra las cifras de Python (pipeline/tg15/clustering_carteras.py). Las pruebas que dependen de data_real se saltan si
// el pipeline aún no publicó esos archivos.
import test from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";
import { existsSync } from "node:fs";
import { leer, leerJSON, ruta } from "./_util.mjs";

const require = createRequire(import.meta.url);
const R = require("../../js/recomendaciones.js");
const C = require("../../js/lib/clustering_core.js");
const s = (id, dir, extra) => Object.assign({ id, dir }, extra);
const regr = (dir, cruza) => s("regresion", dir, { cruza });

test("cuatro señales: SUBE con 3 o 4, BAJA con 0 o 1", () => {
  let r = R.recomendar([s("clasificadores", "BAJA"), regr("SUBE", false), s("tendencia", "SUBE"), s("texto", "SUBE")]);
  assert.equal(r.direccion, "SUBE"); assert.equal(r.aFavor.length, 3); assert.equal(r.disponibles, 4);
  r = R.recomendar([s("clasificadores", "SUBE"), regr("BAJA", false), s("tendencia", "BAJA"), s("texto", "BAJA")]);
  assert.equal(r.direccion, "BAJA");
  r = R.recomendar([s("clasificadores", "SUBE"), regr("SUBE", false), s("tendencia", "SUBE"), s("texto", "SUBE")]);
  assert.equal(r.direccion, "SUBE"); assert.equal(r.fuerza, "alta");
});

test("cuatro señales con empate 2 a 2: decide la de los clasificadores y la fuerza es baja", () => {
  let r = R.recomendar([s("clasificadores", "SUBE"), regr("BAJA", false), s("tendencia", "BAJA"), s("texto", "SUBE")]);
  assert.equal(r.direccion, "SUBE"); assert.equal(r.fuerza, "baja");
  r = R.recomendar([s("clasificadores", "BAJA"), regr("SUBE", false), s("tendencia", "SUBE"), s("texto", "BAJA")]);
  assert.equal(r.direccion, "BAJA"); assert.equal(r.fuerza, "baja");
});

test("sin archivo 12 o sin el activo en él, rige la regla de tres (el resultado no cambia)", () => {
  const c10 = leerJSON("data", "10_dashboard_mercado.json"), c05 = leerJSON("data", "05_clasificadores_binarios.json"), c06 = leerJSON("data", "06_regresores_precio_30d.json");
  for (const a of c10) {
    assert.equal(R.senales(a.ticker, c05, c06, c10, null).length, 3);
    assert.deepEqual(R.recomendar(R.senales(a.ticker, c05, c06, c10, null)), R.recomendar(R.senales(a.ticker, c05, c06, c10)));
  }
  const c12 = { k_principal: 10, senal_por_activo: [{ ticker: "AAPL", prob_k10: 0.62, documentos: 30 }] };
  const sa = R.senales("AAPL", c05, c06, c10, c12);
  assert.equal(sa.length, 4); assert.equal(sa[3].dir, "SUBE");
  assert.equal(R.senales("SPY", c05, c06, c10, c12).length, 3);
  assert.equal(R.senales("AAPL", c05, c06, c10, { k_principal: 10, senal_por_activo: [{ ticker: "AAPL", prob_k10: 0.5 }] })[3].dir, "BAJA", "0,5 no supera la mediana");
});

test("páginas TG15: cada una carga su módulo y la librería común antes de common.js", () => {
  const paginas = ["noticias", "sentimiento", "senal_texto", "clustering_carteras", "clustering_activos", "grafo_correlacion", "series_tiempo", "interpretabilidad"];
  for (const p of paginas) {
    const h = leer(p + ".html");
    assert.ok(h.indexOf("js/lib/tg15.js") < h.indexOf("js/common.js"), p);
    assert.match(h, new RegExp(`<script src="js/${p}.js"></script>`));
    assert.match(h, /data-i18n="tg15\.aviso_educativo"/, p + ": aviso educativo");
    assert.match(h, /<div id="tg15-cuerpo"/, p + ": contenedor propio (main ya es #contenido)");
    const m = require(`../../js/${p}.js`);
    assert.match(m.ARCHIVO, /^1[1-7]_[a-z_]+\.json$/, p);
  }
});

test("utilidades puras de las páginas", () => {
  assert.equal(require("../../js/senal_texto.js").incluyeAzar([0.42, 0.66]), true);
  assert.equal(require("../../js/senal_texto.js").incluyeAzar([0.55, 0.7]), false);
  assert.equal(require("../../js/interpretabilidad.js").nivelPSI("revisar"), "alerta");
  assert.equal(require("../../js/noticias.js").nivelFuente({ estado: "parcial" }), "medio");
  const g = require("../../js/clustering_activos.js").grupos({ activos: [{ ticker: "A", grupo_jerarquico: 2 }, { ticker: "B", grupo_jerarquico: 1 }, { ticker: "C", grupo_jerarquico: 2 }] });
  assert.deepEqual(g, [{ grupo: 1, activos: ["B"] }, { grupo: 2, activos: ["A", "C"] }]);
  const txt = require("../../js/clustering_carteras.js").textoReporte({ cartera: "X", corte: 0.5, grupos: [["A", "B"]], m: { activos: 2, grupos: 1, volatilidad_anual_pct: 10 } }, [["ENC", "1.00", "alerta", "Concentrada."]], "No es asesoría de inversión.");
  assert.match(txt, /Grupo 1: A, B/); assert.match(txt, /No es asesoría de inversión/);
});

const hay = existsSync(ruta("data_real", "13_clustering_carteras.json")) && existsSync(ruta("data_real", "04_matriz_correlacion_covarianza.json"));
test("Misión 4: el núcleo de JS da las mismas métricas que Python para las cinco carteras", { skip: !hay && "data_real/13 aún no publicado" }, () => {
  const c13 = leerJSON("data_real", "13_clustering_carteras.json"), c04 = leerJSON("data_real", "04_matriz_correlacion_covarianza.json");
  const cerca = (a, b, msg) => (b === null ? assert.ok(Number.isNaN(a) || a === null, msg) : assert.ok(Math.abs(a - b) < 1e-4, `${msg}: ${a} vs ${b}`));
  assert.equal(c13.carteras.length, 5);
  for (const c of c13.carteras) {
    const r = C.reporte(c04, c.pesos, c13.metodo.corte_principal, c.nombre), m = c.metricas;
    assert.equal(r.m.grupos, m.grupos, c.nombre + " grupos");
    cerca(r.m.ENC, m.enc, c.nombre + " ENC");
    cerca(r.m.peso_mayor_grupo, m.peso_mayor_grupo, c.nombre + " mayor grupo");
    cerca(r.m.DR, m.razon_diversificacion, c.nombre + " DR");
    cerca(r.m.corr_media_pond, m.correlacion_media_ponderada, c.nombre + " correlación");
    cerca(r.m.cofenetica, m.cofenetica, c.nombre + " cofenética");
    cerca(r.m.silueta, m.silueta, c.nombre + " silueta");
    cerca(r.m.volatilidad_anual_pct, m.volatilidad_anual_pct, c.nombre + " volatilidad");
  }
});
