/* Noticias y calidad (noticias.html) — TG15 Grupo D, Misión 1. Lee data_real/11_noticias_calidad.json.
   Muestra la calidad por activo (con «baja confianza» en palabra), las fuentes (también las que fallaron), la
   comparación de las dos reglas de deduplicación y el robots.txt de las fuentes nuevas. Ninguna cifra va escrita aquí. */
(function (global) {
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "11_noticias_calidad.json";

  /** Nivel de cada fuente según su registro. */
  const nivelFuente = f => (f.estado === "ok" ? "bueno" : f.estado === "parcial" ? "medio" : "alerta");
  /** Activos con baja confianza (menos documentos que el mínimo). */
  const bajaConfianza = d => d.calidad_por_activo.filter(c => c.baja_confianza).map(c => c.ticker);

  if (typeof module !== "undefined" && module.exports) module.exports = { ARCHIVO, nivelFuente, bajaConfianza };
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc, TG = global.TG15;

  function pintar(d) {
    const caja = document.getElementById("tg15-cuerpo");
    if (!d) { caja.innerHTML = `<p class="mut">${esc(t("tg15.sin_datos", { archivo: ARCHIVO }))}</p>`; return; }
    const conDatos = d.fuentes.filter(f => f.documentos > 0).length, fallidas = d.fuentes.filter(f => f.estado === "falló").length;
    const dd = d.deduplicacion;
    let h = TG.kpis([
      [t("noticias.kpi_fecha"), esc(EIA.fmt.fecha(d.fecha_recoleccion))],
      [t("noticias.kpi_crudos"), esc(EIA.fmt.ent(dd.crudos))],
      [t("noticias.kpi_unicos"), esc(EIA.fmt.ent(dd.unicos_ambas))],
      [t("noticias.kpi_fuentes"), esc(EIA.fmt.ent(conDatos))],
      [t("noticias.kpi_fallidas"), esc(EIA.fmt.ent(fallidas))]
    ]);
    const filas = d.calidad_por_activo.map(c => [esc(c.ticker), esc(EIA.fmt.ent(c.documentos)), esc(EIA.fmt.ent(c.fuentes)), esc(TG.pct(c.pct_repeticion)),
      esc(TG.pct(c.pct_ultimos_7_dias)), c.fuente_principal_7d ? `${esc(c.fuente_principal_7d)} (${esc(TG.pct(c.pct_fuente_principal_7d))})` : "—",
      c.baja_confianza ? TG.estado("alerta", t("noticias.baja_confianza")) : TG.estado("bueno", t("noticias.suficiente"))]);
    h += TG.tabla(t("noticias.calidad_titulo"), [t("tg15.activo"), t("noticias.col_documentos"), t("noticias.col_fuentes"), t("noticias.col_repeticion"),
      t("noticias.col_recientes"), t("noticias.col_fuente_principal"), t("noticias.col_confianza")], filas);
    const baja = bajaConfianza(d);
    h += `<p class="mut">${esc(t("noticias.calidad_ayuda", { n: d.minimo_documentos }))} ${esc(baja.length ? t("noticias.hay_baja", { activos: baja.join(", ") }) : t("noticias.sin_baja"))}</p>`;
    const r7 = d.ultimos_7_dias;
    if (r7.fuente_principal) h += `<p>${esc(t("noticias.recientes_texto", { n: EIA.fmt.ent(r7.documentos), fuente: r7.fuente_principal, pct: TG.pct(r7.pct_fuente_principal) }))}</p>`;
    let html = TG.seccion("h-calidad", t("noticias.calidad_seccion"), h);

    const ff = d.fuentes.map(f => [esc(f.fuente) + (f.nueva_del_grupo ? ` <span class="chip chip-conf">${esc(t("noticias.nueva"))}</span>` : ""),
      esc(EIA.fmt.ent(f.documentos)), esc(EIA.fmt.ent(f.consultas)), esc(EIA.fmt.ent(f.fallas)),
      TG.estado(nivelFuente(f), t("noticias.estado_" + (f.estado === "falló" ? "fallo" : f.estado))), f.errores.length ? `<code>${esc(f.errores[0])}</code>` : ""]);
    html += TG.seccion("h-fuentes", t("noticias.fuentes_titulo"), TG.tabla(t("noticias.fuentes_titulo"),
      [t("noticias.col_fuente"), t("noticias.col_documentos"), t("noticias.col_consultas"), t("noticias.col_fallas"), t("noticias.col_estado"), t("noticias.col_nota")], ff),
      t("noticias.fuentes_ayuda"));

    let dh = TG.kpis([
      [t("noticias.dedup_crudos"), esc(EIA.fmt.ent(dd.crudos))], [t("noticias.dedup_titulo_quedan"), esc(EIA.fmt.ent(dd.unicos_titulo))],
      [t("noticias.dedup_coseno_quedan"), esc(EIA.fmt.ent(dd.unicos_coseno))], [t("noticias.dedup_ambas"), esc(EIA.fmt.ent(dd.unicos_ambas))],
      [t("noticias.dedup_solo_coseno"), esc(EIA.fmt.ent(dd.eliminados_solo_por_coseno))]]);
    if (dd.ejemplos.length) {
      dh += `<h3>${esc(t("noticias.ejemplos_titulo"))}</h3><ol class="tg15-lista">${dd.ejemplos.map(e => `<li><strong>${esc(e.ticker)}</strong> · ${esc(t("noticias.coseno", { valor: TG.n(e.coseno, 3) }))}<br>«${esc(e.a)}» (${esc(e.fuente_a)})<br>«${esc(e.b)}» (${esc(e.fuente_b)})</li>`).join("")}</ol>`;
    }
    html += TG.seccion("h-dedup", t("noticias.dedup_titulo"), dh, t("noticias.dedup_ayuda", { umbral: TG.n(dd.umbral_coseno, 1) }));

    const rob = Object.entries(d.robots_fuentes_nuevas || {}).map(([f, r]) => `<li><strong>${esc(f)}</strong> · <a href="${esc(r.url)}" rel="noopener" target="_blank">robots.txt</a>: ` +
      (r.error ? esc(t("noticias.robots_error", { error: r.error })) : `<code>${r.lineas_relevantes.map(esc).join(" · ")}</code>`) + "</li>").join("");
    html += TG.seccion("h-robots", t("noticias.robots_titulo"), `<ul class="tg15-lista">${rob}</ul><p class="mut">${esc(t("noticias.user_agent", { ua: d.user_agent || "—" }))}</p>`);
    caja.innerHTML = html;
  }

  EIA.modulo({ id: "noticias", cargar: () => EIA.datos(ARCHIVO, { modo: "real" }).catch(() => null), pintar });
})(typeof window !== "undefined" ? window : globalThis);
