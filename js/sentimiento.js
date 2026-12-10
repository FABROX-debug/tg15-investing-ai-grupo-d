/* Comparación de motores de sentimiento (sentimiento.html) — TG15 Grupo D, Misión 2 (Guía 3). Lee el bloque «motores»
   de data_real/12_senal_texto.json: cinco motores (el quinto, Twitter-RoBERTa, es del grupo) contra la etiqueta del autor
   en StockTwits, con cobertura, exactitud, exactitud balanceada, tiempo y la tasa base como referencia. */
(function (global) {
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "12_senal_texto.json";

  /** Motores ordenados por exactitud balanceada (desc.); sin dato al final. */
  const ordenar = tabla => tabla.slice().sort((a, b) => (b.exactitud_balanceada ?? -1) - (a.exactitud_balanceada ?? -1));

  if (typeof module !== "undefined" && module.exports) module.exports = { ARCHIVO, ordenar };
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc, TG = global.TG15;

  function pintar(d) {
    const caja = document.getElementById("tg15-cuerpo");
    if (!d || !d.motores) { caja.innerHTML = `<p class="mut">${esc(t("tg15.sin_datos", { archivo: ARCHIVO }))}</p>`; return; }
    const m = d.motores, origen = Object.entries(m.origen_mensajes).map(([k, v]) => `${k}: ${EIA.fmt.ent(v)}`).join(" · ");
    let h = TG.kpis([
      [t("sentimiento.mensajes"), esc(EIA.fmt.ent(m.mensajes_etiquetados))],
      [t("sentimiento.tasa_base"), esc(TG.n(m.tasa_base, 3))],
      [t("sentimiento.contradicciones"), esc(EIA.fmt.ent(m.contradicciones))],
      [t("sentimiento.recomendado"), esc(m.recomendado)]
    ]);
    h += `<p>${esc(t("sentimiento.lectura", { fecha: EIA.fmt.fecha(m.fecha), origen }))}</p>`;
    let html = TG.seccion("h-resumen", t("tg15.resumen"), h, t("sentimiento.referencia_ayuda", { clase: m.clase_mayoritaria }));

    const filas = ordenar(m.tabla).map(x => ({ clase: x.motor === m.recomendado ? "tg15-grupo" : "", celdas: [esc(x.motor) + (x.nuevo_del_grupo ? ` <span class="chip chip-conf">${esc(t("noticias.nueva"))}</span>` : ""),
      esc(TG.pct(x.cobertura_pct)), esc(TG.n(x.exactitud, 3)), esc(TG.n(x.exactitud_balanceada, 3)), esc(TG.n(x.exactitud_sobre_todos, 3)), esc(TG.n(x.ms_por_mensaje, 1)), TG.siNo(x.supera_tasa_base)] }));
    html += TG.seccion("h-tabla", t("sentimiento.tabla"), TG.tabla(t("sentimiento.tabla"),
      [t("sentimiento.col_motor"), t("sentimiento.col_cobertura"), t("sentimiento.col_exactitud"), t("sentimiento.col_ba"), t("sentimiento.col_todos"), t("sentimiento.col_ms"), t("sentimiento.col_tasa_base")], filas) +
      TG.barras(ordenar(m.tabla).map(x => ({ etiqueta: x.clave, valor: x.exactitud_balanceada || 0, destacado: x.motor === m.recomendado })), { min: 0, max: 1, ref: 0.5, refTexto: t("sentimiento.azar"), titulo: t("sentimiento.col_ba") }),
      t("sentimiento.tabla_ayuda", { criterio: m.criterio_recomendado }));

    const ej = m.ejemplos_contradiccion.map(e => `<li><strong>${esc(e.ticker)}</strong> · ${esc(t("sentimiento.autor", { etiqueta: e.autor }))} · ` +
      ["vader", "lm", "finbert", "llm", "roberta"].map(k => `${esc(k)}: ${esc(e[k])}`).join(", ") + `<br><q>${esc(e.texto)}</q></li>`).join("");
    html += TG.seccion("h-contra", t("sentimiento.contradicciones"), `<p>${esc(m.regla_contradicciones)}</p><ol class="tg15-lista">${ej}</ol>`,
      t("sentimiento.contradicciones_ayuda", { n: EIA.fmt.ent(m.contradicciones), total: EIA.fmt.ent(m.mensajes_etiquetados) }));
    caja.innerHTML = html;
  }

  EIA.modulo({ id: "sentimiento", cargar: () => EIA.datos(ARCHIVO, { modo: "real" }).catch(() => null), pintar });
})(typeof window !== "undefined" ? window : globalThis);
