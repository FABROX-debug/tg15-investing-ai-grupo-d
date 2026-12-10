/* Grafo de correlación (grafo_correlacion.html) — TG15 Grupo D, Tema 11. Lee data_real/16_grafo_correlacion.json.
   Red de activos con aristas rho >= umbral, centralidades y comparación con mil redes aleatorias de la misma densidad. */
(function (global) {
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "16_grafo_correlacion.json";

  /** Nodos ordenados por centralidad de grado (desc.). */
  const ranking = d => d.nodos.slice().sort((a, b) => b.centralidad_grado - a.centralidad_grado || a.ticker.localeCompare(b.ticker));

  if (typeof module !== "undefined" && module.exports) module.exports = { ARCHIVO, ranking };
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc, TG = global.TG15;

  function svgRed(d) {
    const W = 640, H = 460, P = 30, pos = {};
    d.nodos.forEach(n => { pos[n.ticker] = [P + n.x * (W - 2 * P), P + n.y * (H - 2 * P)]; });
    const ar = d.aristas.map(a => `<line x1="${pos[a.a][0].toFixed(1)}" y1="${pos[a.a][1].toFixed(1)}" x2="${pos[a.b][0].toFixed(1)}" y2="${pos[a.b][1].toFixed(1)}" class="tg15-arista" stroke-width="${(1 + 4 * (a.rho - d.metodo.umbral_correlacion)).toFixed(2)}"></line>`).join("");
    const no = d.nodos.map(n => `<g><circle cx="${pos[n.ticker][0].toFixed(1)}" cy="${pos[n.ticker][1].toFixed(1)}" r="${(5 + 14 * n.centralidad_grado).toFixed(1)}" class="tg15-nodo${n.del_grupo_d ? " tg15-nodo-grupo" : ""}"><title>${esc(n.ticker)}</title></circle>` +
      `<text x="${(pos[n.ticker][0] + 8).toFixed(1)}" y="${(pos[n.ticker][1] - 8).toFixed(1)}" class="tg15-eje${n.del_grupo_d ? " tg15-fuerte" : ""}">${esc(n.ticker)}</text></g>`).join("");
    return `<svg class="tg15-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(t("grafo_correlacion.red"))}">${ar}${no}</svg>`;
  }

  function pintar(d) {
    const caja = document.getElementById("tg15-cuerpo");
    if (!d) { caja.innerHTML = `<p class="mut">${esc(t("tg15.sin_datos", { archivo: ARCHIVO }))}</p>`; return; }
    const red = d.red, ref = d.referencia;
    let h = TG.kpis([
      [t("grafo_correlacion.aristas"), esc(EIA.fmt.ent(red.aristas))],
      [t("grafo_correlacion.densidad"), esc(TG.n(red.densidad, 3))],
      [t("grafo_correlacion.agrupamiento"), esc(TG.n(red.agrupamiento_medio, 3))],
      [t("grafo_correlacion.agrupamiento_azar"), esc(TG.n(ref.agrupamiento_medio, 3))],
      [t("tg15.supera_referencia"), TG.siNo(ref.supera)]
    ]);
    h += `<p>${esc(t("grafo_correlacion.lectura", { umbral: TG.n(d.metodo.umbral_correlacion, 1), p95: TG.n(ref.agrupamiento_p95, 3), rep: EIA.fmt.ent(d.metodo.repeticiones_aleatorias) }))}</p>`;
    h += `<p>${esc(t("grafo_correlacion.componentes", { lista: red.componentes.join(", ") }))}</p>`;
    let html = TG.seccion("h-resumen", t("tg15.resumen"), h, t("grafo_correlacion.referencia_ayuda"));
    html += TG.seccion("h-red", t("grafo_correlacion.red"), svgRed(d), t("grafo_correlacion.red_ayuda"));
    const filas = ranking(d).map(n => [esc(n.ticker) + (n.del_grupo_d ? " ★" : ""), esc(n.sector), esc(EIA.fmt.ent(n.grado)), esc(TG.n(n.centralidad_grado, 3)),
      esc(TG.n(n.centralidad_intermediacion, 3)), esc(TG.n(n.centralidad_vector, 3))]);
    html += TG.seccion("h-central", t("grafo_correlacion.centralidad"), TG.tabla(t("grafo_correlacion.centralidad"),
      [t("tg15.activo"), t("clustering_activos.col_sector"), t("grafo_correlacion.col_grado"), t("grafo_correlacion.col_c_grado"), t("grafo_correlacion.col_c_inter"), t("grafo_correlacion.col_c_vector")], filas),
      t("grafo_correlacion.centralidad_ayuda", { top: d.top_centralidad.join(", ") }));
    caja.innerHTML = html;
  }

  EIA.modulo({ id: "grafo_correlacion", cargar: () => EIA.datos(ARCHIVO, { modo: "real" }).catch(() => null), pintar });
})(typeof window !== "undefined" ? window : globalThis);
