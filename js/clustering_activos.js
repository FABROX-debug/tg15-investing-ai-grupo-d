/* Clustering de activos (clustering_activos.html) — TG15 Grupo D, Tema 9. Lee data_real/14_clustering_activos.json.
   Dendrograma de Ward, K elegido por silueta, comparación con k-medias y con la referencia (agrupación por sector). */
(function (global) {
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "14_clustering_activos.json";

  /** Activos de cada grupo jerárquico, en orden de número de grupo. */
  function grupos(d) {
    const g = {};
    d.activos.forEach(a => { (g[a.grupo_jerarquico] = g[a.grupo_jerarquico] || []).push(a.ticker); });
    return Object.keys(g).sort((a, b) => a - b).map(k => ({ grupo: Number(k), activos: g[k] }));
  }

  if (typeof module !== "undefined" && module.exports) module.exports = { ARCHIVO, grupos };
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc, TG = global.TG15;

  function pintar(d) {
    const caja = document.getElementById("tg15-cuerpo");
    if (!d) { caja.innerHTML = `<p class="mut">${esc(t("tg15.sin_datos", { archivo: ARCHIVO }))}</p>`; return; }
    const m = d.metricas, ref = d.referencia;
    let h = TG.kpis([
      [t("clustering_activos.k"), esc(EIA.fmt.ent(d.metodo.k_elegido))],
      [t("clustering_activos.sil_jer"), esc(TG.n(m.silueta_jerarquico, 3))],
      [t("clustering_activos.sil_km"), esc(TG.n(m.silueta_kmedias, 3))],
      [t("clustering_activos.sil_ref"), esc(TG.n(ref.silueta_sector, 3))],
      [t("tg15.supera_referencia"), TG.siNo(ref.supera)]
    ]);
    h += `<p>${esc(t("clustering_activos.lectura", { sesiones: EIA.fmt.ent(d.metodo.sesiones), desde: EIA.fmt.fecha(d.metodo.desde), hasta: EIA.fmt.fecha(d.metodo.hasta) }))}</p>`;
    let html = TG.seccion("h-resumen", t("tg15.resumen"), h, t("clustering_activos.referencia_ayuda"));

    const grupoD = d.activos.filter(a => a.del_grupo_d).map(a => a.ticker);
    html += TG.seccion("h-dendro", t("clustering_activos.dendrograma"),
      TG.dendrograma(d.dendrograma.icoord, d.dendrograma.dcoord, d.dendrograma.hojas, { corte: d.dendrograma.altura_corte, titulo: t("clustering_activos.dendrograma"), destacar: grupoD }),
      t("clustering_activos.dendrograma_ayuda"));

    const filas = grupos(d).map(g => [esc(t("clustering_activos.grupo_n", { n: g.grupo })), esc(EIA.fmt.ent(g.activos.length)),
      g.activos.map(x => (grupoD.includes(x) ? `<strong>${esc(x)}</strong>` : esc(x))).join(", ")]);
    html += TG.seccion("h-grupos", t("clustering_activos.grupos"), TG.tabla(t("clustering_activos.grupos"),
      [t("clustering_activos.col_grupo"), t("clustering_activos.col_n"), t("clustering_activos.col_activos")], filas), t("clustering_activos.grupos_ayuda"));

    const ks = Object.entries(d.siluetas_por_k).map(([k, v]) => ({ etiqueta: "K = " + k, valor: v, destacado: Number(k) === d.metodo.k_elegido }));
    const ari = [[t("clustering_activos.ari_jk"), m.ari_jerarquico_vs_kmedias], [t("clustering_activos.ari_js"), m.ari_jerarquico_vs_sector],
      [t("clustering_activos.ari_ks"), m.ari_kmedias_vs_sector], [t("clustering_activos.ari_jg"), m.ari_jerarquico_vs_grupo_sistema]].map(([a, b]) => [esc(a), esc(TG.n(b, 3))]);
    html += TG.seccion("h-metricas", t("clustering_activos.metricas"),
      TG.barras(ks, { min: 0, max: Math.max(...ks.map(k => k.valor)) * 1.15, titulo: t("clustering_activos.siluetas") }) +
      TG.tabla(t("clustering_activos.ari_titulo"), [t("clustering_activos.col_comparacion"), "ARI"], ari), t("clustering_activos.ari_ayuda"));

    const det = d.activos.map(a => [esc(a.ticker) + (a.del_grupo_d ? " ★" : ""), esc(a.sector), esc(a.grupo_sistema), esc(EIA.fmt.ent(a.grupo_jerarquico)), esc(EIA.fmt.ent(a.grupo_kmedias))]);
    html += TG.seccion("h-detalle", t("clustering_activos.detalle"), TG.tabla(t("clustering_activos.detalle"),
      [t("tg15.activo"), t("clustering_activos.col_sector"), t("clustering_activos.col_grupo_sistema"), t("clustering_activos.col_jer"), t("clustering_activos.col_km")], det), t("tg15.estrella_grupo"));
    caja.innerHTML = html;
  }

  EIA.modulo({ id: "clustering_activos", cargar: () => EIA.datos(ARCHIVO, { modo: "real" }).catch(() => null), pintar });
})(typeof window !== "undefined" ? window : globalThis);
