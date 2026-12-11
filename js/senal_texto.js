/* Señal de texto (senal_texto.html) — TG15 Grupo D, Misiones 2 y 3A (Guías 4 y 5). Lee data_real/12_senal_texto.json.
   Clasificador con división cronológica (AUC con IC 95 % frente a 0,5 y a la tasa base), AUC sin palabras del activo,
   encogimiento con K = 3, 10 y 30, integración con la regla de cuatro señales y prueba de permutación. */
(function (global) {
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "12_senal_texto.json";

  /** ¿El IC 95 % del AUC incluye 0,5? (entonces no se distingue del azar). */
  const incluyeAzar = ic => Array.isArray(ic) && ic[0] <= 0.5 && 0.5 <= ic[1];

  if (typeof module !== "undefined" && module.exports) module.exports = { ARCHIVO, incluyeAzar };
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc, TG = global.TG15;

  function pintar(d) {
    const caja = document.getElementById("tg15-cuerpo");
    if (!d || !d.modelo) { caja.innerHTML = `<p class="mut">${esc(t("tg15.sin_datos", { archivo: ARCHIVO }))}</p>`; return; }
    const m = d.modelo, ig = d.integracion, azar = incluyeAzar(m.auc_ic95);
    let h = TG.kpis([
      [t("senal_texto.auc"), esc(TG.n(m.auc, 3))],
      [t("senal_texto.ic"), esc(`${TG.n(m.auc_ic95[0], 3)} – ${TG.n(m.auc_ic95[1], 3)}`)],
      [t("senal_texto.auc_sin"), esc(TG.n(m.auc_sin_palabras_activo, 3))],
      [t("senal_texto.cambian"), esc(t("tg15.n_de_m", { n: ig.cambian_con_texto_grupo, m: ig.activos.length }))],
      [t("senal_texto.dias"), esc(EIA.fmt.ent(d.validacion_prospectiva.dias))]
    ]);
    h += `<p>${azar ? TG.estado("alerta", t("senal_texto.no_supera_azar")) : TG.estado("bueno", t("senal_texto.supera_azar"))}</p>`;
    h += `<p>${esc(t("senal_texto.lectura", { elegido: m.elegido, tr: EIA.fmt.ent(m.entrenamiento), te: EIA.fmt.ent(m.prueba), tbtr: TG.n(m.tasa_base_entrenamiento, 3), tbte: TG.n(m.tasa_base_prueba, 3) }))}</p>`;
    h += `<p class="mut">${esc(d.validacion_prospectiva.nota)}</p>`;
    let html = TG.seccion("h-resumen", t("tg15.resumen"), h, t("senal_texto.referencia_ayuda"));

    const comp = m.comparacion.map(x => ({ clase: x.modelo === m.elegido ? "tg15-grupo" : "", celdas: [esc(x.modelo), esc(TG.n(x.auc, 3)), esc(`${TG.n(x.auc_ic95[0], 3)} – ${TG.n(x.auc_ic95[1], 3)}`),
      esc(TG.n(x.exactitud_balanceada, 3)), esc(TG.n(x.brier, 3)), incluyeAzar(x.auc_ic95) ? TG.estado("alerta", t("senal_texto.incluye")) : TG.estado("bueno", t("senal_texto.excluye"))] }));
    const cal = m.calibracion.map(c => [esc(TG.n(c.predicha, 2)), esc(TG.n(c.real, 2))]);
    html += TG.seccion("h-modelo", t("senal_texto.modelo"), TG.tabla(t("senal_texto.modelo"),
      [t("series_tiempo.col_modelo"), "AUC", t("senal_texto.ic"), t("sentimiento.col_ba"), "Brier", t("senal_texto.col_azar")], comp) +
      TG.tabla(t("senal_texto.calibracion"), [t("senal_texto.col_predicha"), t("senal_texto.col_real")], cal),
      t("senal_texto.modelo_ayuda", { caida: TG.n(m.caida_auc, 3), desde: m.prueba_fechas[0], hasta: m.prueba_fechas[1] }));

    const sen = d.senal_por_activo.map(s => [esc(s.ticker), esc(EIA.fmt.ent(s.documentos)), esc(EIA.fmt.ent(s.fuentes)), esc(TG.n(s.prob_cruda, 3)), esc(TG.n(s.prob_k3, 3)),
      `<strong>${esc(TG.n(s.prob_k10, 3))}</strong>`, esc(TG.n(s.prob_k30, 3)), TG.direccion(s.prob_k10 > d.referencia_mediana ? "SUBE" : "BAJA")]);
    html += TG.seccion("h-senal", t("senal_texto.por_activo"), TG.tabla(t("senal_texto.por_activo"),
      [t("tg15.activo"), t("noticias.col_documentos"), t("noticias.col_fuentes"), t("senal_texto.col_cruda"), "K = 3", "K = 10", "K = 30", t("senal_texto.col_voto")], sen),
      t(d.cambian_de_lado_k3_k30.length ? "senal_texto.k_cambian" : "senal_texto.k_no_cambian", { lista: d.cambian_de_lado_k3_k30.join(", "), n: EIA.fmt.ent(d.titulares_puntuados) }));

    const fil = ig.activos.map(a => ({ clase: ig.cambian_con_texto.includes(a.ticker) ? "tg15-grupo" : "", celdas: [esc(a.ticker), TG.direccion(a.clasificadores), TG.direccion(a.regresion), TG.direccion(a.tendencia),
      TG.direccion(a.voto_texto), TG.direccion(a.recomendacion_3_senales), TG.direccion(a.recomendacion_4_senales), esc(t("tg15.n_de_m", { n: a.fuerza, m: a.de }))] }));
    const p = ig.permutacion;
    html += TG.seccion("h-integra", t("senal_texto.integracion"), `<p>${esc(ig.regla)}</p>` + TG.tabla(t("senal_texto.integracion"),
      [t("tg15.activo"), t("recomendaciones.nombre_clasificadores"), t("senal_texto.col_regresion"), t("recomendaciones.nombre_tendencia"), t("senal_texto.col_texto"), t("senal_texto.col_tres"), t("senal_texto.col_cuatro"), t("senal_texto.col_fuerza")], fil) +
      `<p>${esc(t("senal_texto.permutacion", { b: EIA.fmt.ent(p.barajadas), obs: p.observado, media: TG.n(p.media_barajadas, 2), p: TG.n(p.valor_p, 3) }))}</p>` +
      `<p><a href="recomendaciones.html">${esc(t("nav.recomendaciones"))}</a></p>`,
      t(ig.cambian_con_texto.length ? "senal_texto.cambian_lista" : "senal_texto.cambian_ninguno", { lista: ig.cambian_con_texto.join(", ") }));
    caja.innerHTML = html;
  }

  EIA.modulo({ id: "senal_texto", cargar: () => EIA.datos(ARCHIVO, { modo: "real" }).catch(() => null), pintar });
})(typeof window !== "undefined" ? window : globalThis);
