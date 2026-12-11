/* Interpretabilidad y deriva (interpretabilidad.html) — TG15 Grupo D, Temas 13 y 14. Lee data_real/17_interpretabilidad.json.
   Importancia propia del bosque frente a permutación (referencia), semáforo PSI y clasificadores frente a la tasa base. */
(function (global) {
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "17_interpretabilidad.json";

  /** Nivel visual de cada estado PSI. */
  const nivelPSI = e => ({ estable: "bueno", vigilar: "medio", revisar: "alerta" }[e] || "info");

  if (typeof module !== "undefined" && module.exports) module.exports = { ARCHIVO, nivelPSI };
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc, TG = global.TG15;

  function pintar(d) {
    const caja = document.getElementById("tg15-cuerpo");
    if (!d) { caja.innerHTML = `<p class="mut">${esc(t("tg15.sin_datos", { archivo: ARCHIVO }))}</p>`; return; }
    const c = d.comparacion, s = d.semaforo, m = d.modelo;
    let h = TG.kpis([
      [t("interpretabilidad.auc"), esc(TG.n(m.auc_prueba, 3))],
      [t("interpretabilidad.spearman"), esc(TG.n(c.spearman, 3))],
      [t("interpretabilidad.top5"), esc(t("tg15.n_de_m", { n: c.coinciden_top5, m: 5 }))],
      [t("tg15.supera_referencia"), TG.siNo(c.supera)],
      [t("interpretabilidad.semaforo"), TG.estado(nivelPSI(s.general), t("interpretabilidad.psi_" + s.general))]
    ]);
    h += `<p>${esc(t("interpretabilidad.lectura", { modelo: m.tipo }))}</p>`;
    let html = TG.seccion("h-resumen", t("tg15.resumen"), h, c.criterio);

    const imp = d.importancias.map(v => [esc(v.variable), esc(TG.n(v.propia, 4)), esc(TG.n(v.permutacion, 4)), esc(TG.n(v.permutacion_de, 4))]);
    html += TG.seccion("h-imp", t("interpretabilidad.importancias"),
      TG.barras(d.importancias.slice(0, 10).map(v => ({ etiqueta: v.variable, valor: v.propia })), { max: Math.max(...d.importancias.map(v => v.propia)) * 1.15, dec: 3, titulo: t("interpretabilidad.col_propia") }) +
      TG.tabla(t("interpretabilidad.importancias"), [t("interpretabilidad.col_variable"), t("interpretabilidad.col_propia"), t("interpretabilidad.col_perm"), t("interpretabilidad.col_perm_de")], imp),
      t("interpretabilidad.importancias_ayuda", { top_modelo: c.top5_modelo.join(", "), top_perm: c.top5_permutacion.join(", ") }));

    const ps = s.variables.map(v => [esc(v.variable), esc(TG.n(v.psi, 3)), TG.estado(nivelPSI(v.estado), t("interpretabilidad.psi_" + v.estado))]);
    html += TG.seccion("h-psi", t("interpretabilidad.semaforo"), TG.tabla(t("interpretabilidad.semaforo"), [t("interpretabilidad.col_variable"), "PSI", t("noticias.col_estado")], ps),
      t("interpretabilidad.psi_ayuda", { vigilar: TG.n(s.umbrales.vigilar, 2), revisar: TG.n(s.umbrales.revisar, 2), sesiones: EIA.fmt.ent(s.sesiones_recientes),
        estable: s.conteo.estable, nv: s.conteo.vigilar, nr: s.conteo.revisar }));

    const t13 = d.t13.modelos.map(x => [esc(x.modelo), esc(x.familia), esc(TG.n(x.exactitud, 3)), esc(TG.n(x.auc, 3)), TG.siNo(x.supera_tasa_base), TG.siNo(x.auc_sobre_azar)]);
    html += TG.seccion("h-t13", t("interpretabilidad.t13"), TG.tabla(t("interpretabilidad.t13"),
      [t("series_tiempo.col_modelo"), t("series_tiempo.col_familia"), t("interpretabilidad.col_exactitud"), "AUC", t("interpretabilidad.col_tasa_base"), t("interpretabilidad.col_azar")], t13),
      t("interpretabilidad.t13_ayuda", { tb: TG.n(d.t13.tasa_base_sube, 3), n: d.t13.superan_tasa_base, m: d.t13.total, a: d.t13.auc_sobre_azar }));
    caja.innerHTML = html;
  }

  EIA.modulo({ id: "interpretabilidad", cargar: () => EIA.datos(ARCHIVO, { modo: "real" }).catch(() => null), pintar });
})(typeof window !== "undefined" ? window : globalThis);
