/* Series de tiempo (series_tiempo.html) — TG15 Grupo D, Tema 10. Lee data_real/15_series_tiempo.json.
   ARIMA por activo frente a la persistencia (referencia), con banda del 80 % y comparación con los modelos del Tema 12. */
(function (global) {
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "15_series_tiempo.json";

  /** Puntos de un gráfico de línea: valores → coordenadas dentro de [x0,x1]×[y0,y1]. */
  function escala(min, max, a, b) { return v => (max === min ? (a + b) / 2 : a + (v - min) / (max - min) * (b - a)); }

  if (typeof module !== "undefined" && module.exports) module.exports = { ARCHIVO, escala };
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc, TG = global.TG15;

  function grafico(a) {
    const W = 640, H = 300, hist = a.historia.precios, n0 = hist.length, n = n0 + a.pronostico.length;
    const todos = hist.concat(a.banda_inf, a.banda_sup);
    const sx = escala(0, n - 1, 50, W - 10), sy = escala(Math.min(...todos), Math.max(...todos), H - 30, 10);
    const linea = (vals, off) => vals.map((v, i) => `${sx(i + off).toFixed(1)},${sy(v).toFixed(1)}`).join(" ");
    const banda = linea(a.banda_sup, n0) + " " + a.banda_inf.map((v, i) => `${sx(n0 + i).toFixed(1)},${sy(v).toFixed(1)}`).reverse().join(" ");
    const ejes = [Math.min(...todos), Math.max(...todos)].map(v => `<text x="46" y="${sy(v).toFixed(1)}" text-anchor="end" class="tg15-eje">${esc(TG.n(v, 2))}</text>`).join("");
    return `<svg class="tg15-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(t("series_tiempo.grafico", { ticker: a.ticker }))}">` +
      `<polygon points="${banda}" class="tg15-banda"></polygon><polyline points="${linea(hist, 0)}" class="tg15-linea"></polyline>` +
      `<polyline points="${linea([hist[n0 - 1]].concat(a.pronostico), n0 - 1)}" class="tg15-linea"></polyline>` +
      `<line x1="${sx(n0 - 1)}" x2="${sx(n - 1)}" y1="${sy(a.persistencia)}" y2="${sy(a.persistencia)}" class="tg15-linea-b"></line>${ejes}</svg>`;
  }

  function pintar(d) {
    const caja = document.getElementById("tg15-cuerpo");
    if (!d) { caja.innerHTML = `<p class="mut">${esc(t("tg15.sin_datos", { archivo: ARCHIVO }))}</p>`; return; }
    const r = d.resumen;
    let h = TG.kpis([
      [t("series_tiempo.superan"), esc(t("tg15.n_de_m", { n: r.superan_persistencia, m: r.activos }))],
      [t("series_tiempo.mejora_media"), esc(TG.pctSigno(r.mejora_media_pct))],
      [t("series_tiempo.t12_superan"), esc(t("tg15.n_de_m", { n: d.comparacion_t12.superan_persistencia, m: d.comparacion_t12.total }))]
    ]);
    h += `<p>${esc(t("series_tiempo.lectura", { horizonte: EIA.fmt.ent(d.metodo.horizonte) }))}</p>`;
    let html = TG.seccion("h-resumen", t("tg15.resumen"), h, t("series_tiempo.referencia_ayuda"));

    const opciones = d.activos.map((a, i) => `<option value="${i}">${esc(a.ticker)}</option>`).join("");
    html += TG.seccion("h-grafico", t("series_tiempo.pronostico"), `<div class="tg15-controles"><label>${esc(t("tg15.activo"))} <select id="st-activo">${opciones}</select></label></div><div id="st-grafico"></div><p class="mut" id="st-nota"></p>`,
      t("series_tiempo.grafico_ayuda"));

    const filas = d.activos.map(a => [esc(a.ticker), esc(`(${a.orden.join(", ")})`), esc(TG.pct(a.mae_pct_modelo, 2)), esc(TG.pct(a.mae_pct_persistencia, 2)),
      esc(TG.pctSigno(a.mejora_vs_persistencia_pct)), esc(TG.pct(a.cobertura_banda_pct)), TG.siNo(a.supera_persistencia)]);
    html += TG.seccion("h-tabla", t("series_tiempo.evaluacion"), TG.tabla(t("series_tiempo.evaluacion"),
      [t("tg15.activo"), t("series_tiempo.col_orden"), t("series_tiempo.col_mae"), t("series_tiempo.col_mae_ref"), t("series_tiempo.col_mejora"), t("series_tiempo.col_cobertura"), t("tg15.supera_referencia")], filas),
      d.metodo.evaluacion);

    const t12 = d.comparacion_t12.modelos.slice().sort((a, b) => b.mejora_vs_persistencia_pct - a.mejora_vs_persistencia_pct)
      .map(m => [esc(m.modelo), esc(m.familia), esc(TG.pctSigno(m.mejora_vs_persistencia_pct, 2)), esc(TG.n(m.r2_retornos_30d, 4)), TG.siNo(m.mejora_vs_persistencia_pct > 0)]);
    html += TG.seccion("h-t12", t("series_tiempo.t12"), TG.tabla(t("series_tiempo.t12"),
      [t("series_tiempo.col_modelo"), t("series_tiempo.col_familia"), t("series_tiempo.col_mejora"), "R²", t("tg15.supera_referencia")], t12), t("series_tiempo.t12_ayuda"));
    caja.innerHTML = html;

    const sel = document.getElementById("st-activo");
    const ver = () => {
      const a = d.activos[Number(sel.value)];
      document.getElementById("st-grafico").innerHTML = grafico(a);
      document.getElementById("st-nota").textContent = t("series_tiempo.nota", { ticker: a.ticker, ultimo: TG.n(a.persistencia, 2), final: TG.n(a.pronostico[a.pronostico.length - 1], 2),
        inf: TG.n(a.banda_inf[a.banda_inf.length - 1], 2), sup: TG.n(a.banda_sup[a.banda_sup.length - 1], 2) });
    };
    sel.addEventListener("change", ver);
    ver();
  }

  EIA.modulo({ id: "series_tiempo", cargar: () => EIA.datos(ARCHIVO, { modo: "real" }).catch(() => null), pintar });
})(typeof window !== "undefined" ? window : globalThis);
