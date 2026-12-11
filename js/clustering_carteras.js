/* Clustering de carteras (clustering_carteras.html) — TG15 Grupo D, Misión 4 (Guía 5 del Lab 14).
   Lee data_real/13_clustering_carteras.json (carteras del sistema y quinta cartera del grupo, con sus métricas calculadas
   en Python) y data_real/04_matriz_correlacion_covarianza.json; recalcula en el navegador con js/lib/clustering_core.js
   (núcleo del profesor, CC BY 4.0), así que la persona puede editar los pesos, cambiar el corte, comparar las carteras y
   descargar el reporte en .txt. Todo con teclado: controles nativos (select, input, button). */
(function (global) {
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "13_clustering_carteras.json";
  const ARCHIVO_MATRIZ = "04_matriz_correlacion_covarianza.json";
  const CORTES = [0.3, 0.5, 0.7];

  /** Reporte en texto plano (lo que se descarga). r = salida de Clustering.reporte. */
  function textoReporte(r, lecturas, aviso) {
    const L = [`Reporte de clustering de la cartera: ${r.cartera}`, `Corte: ${r.corte} · activos: ${r.m.activos} · grupos: ${r.m.grupos}`, ""];
    r.grupos.forEach((g, i) => L.push(`Grupo ${i + 1}: ${g.join(", ")}`));
    L.push("");
    lecturas.forEach(f => L.push(`${f[0]}: ${f[1]} (${f[2]}) — ${f[3]}`));
    L.push(`Volatilidad anual: ${r.m.volatilidad_anual_pct.toFixed(2)} %`, "", aviso);
    return L.join("\n");
  }

  if (typeof module !== "undefined" && module.exports) module.exports = { ARCHIVO, ARCHIVO_MATRIZ, CORTES, textoReporte };
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc, TG = global.TG15, C = global.Clustering;
  let D = null, ultimo = null;

  const nivelTexto = n => t("clustering_carteras.nivel_" + n);

  function pesosEditados() {
    const p = {};
    document.querySelectorAll("#cc-pesos input").forEach(i => { const v = Number(i.value); if (v > 0) p[i.dataset.ticker] = v; });
    return p;
  }

  function cargarPesos() {
    const c = D.c13.carteras[Number(document.getElementById("cc-cartera").value)];
    document.getElementById("cc-pesos").innerHTML = Object.entries(c.pesos).map(([tk, w]) =>
      `<label>${esc(tk)} <input type="number" min="0" max="100" step="0.1" data-ticker="${esc(tk)}" value="${(w * 100).toFixed(1)}" aria-label="${esc(t("clustering_carteras.peso_de", { ticker: tk }))}"></label>`).join("");
  }

  function enviar() {
    const c = D.c13.carteras[Number(document.getElementById("cc-cartera").value)], corte = Number(document.getElementById("cc-corte").value);
    const pesos = pesosEditados(), salida = document.getElementById("cc-reporte");
    if (Object.keys(pesos).length < 2) { salida.innerHTML = `<p class="err" role="alert">${esc(t("clustering_carteras.minimo"))}</p>`; return; }
    const r = C.reporte(D.c04, pesos, corte, c.nombre), lect = C.interpretar(r.m);
    ultimo = { r, lect };
    const filas = lect.map(f => [esc(f[0]), esc(f[1]), TG.estado(f[2], nivelTexto(f[2])), esc(f[3])]);
    const grupos = r.grupos.map((g, i) => [esc(t("clustering_activos.grupo_n", { n: i + 1 })), esc(TG.pct(100 * g.reduce((s, tk) => s + r.pesos[r.tickers.indexOf(tk)], 0))), esc(g.join(", "))]);
    salida.innerHTML = `<h3>${esc(t("clustering_carteras.reporte_de", { cartera: c.nombre, corte: TG.n(corte, 1) }))}</h3>` +
      TG.tabla(t("clustering_carteras.metricas"), [t("clustering_carteras.col_metrica"), t("clustering_carteras.col_valor"), t("noticias.col_estado"), t("clustering_carteras.col_lectura")], filas) +
      TG.tabla(t("clustering_activos.grupos"), [t("clustering_activos.col_grupo"), t("clustering_carteras.col_peso"), t("clustering_activos.col_activos")], grupos) +
      `<p>${esc(t("clustering_carteras.volatilidad", { vol: TG.pct(r.m.volatilidad_anual_pct, 2) }))}</p>`;
    document.getElementById("cc-descargar").disabled = false;
    EIA.ui.anunciar(t("clustering_carteras.anuncio", { cartera: c.nombre, enc: TG.n(r.m.ENC, 2) }));
  }

  function comparar() {
    const corte = Number(document.getElementById("cc-corte").value);
    const rs = D.c13.carteras.map(c => C.reporte(D.c04, c.pesos, corte, c.nombre));
    const menor = rs.reduce((a, b) => (b.m.ENC < a.m.ENC ? b : a));
    const filas = rs.map((r, i) => ({ clase: r === menor ? "tg15-grupo" : "", celdas: [esc(r.cartera) + (D.c13.carteras[i].quinta_del_grupo ? ` <span class="chip chip-conf">${esc(t("noticias.nueva"))}</span>` : ""),
      esc(`${r.m.grupos}/${r.m.activos}`), esc(TG.n(r.m.ENC, 2)), esc(TG.pct(100 * r.m.peso_mayor_grupo, 0)), esc(TG.pct(100 * r.m.peso_dos_mayores, 0)), esc(TG.n(r.m.DR, 2)),
      esc(TG.n(r.m.corr_media_pond, 2)), esc(TG.n(r.m.silueta, 2)), esc(TG.pct(r.m.volatilidad_anual_pct, 1))] }));
    document.getElementById("cc-comparacion").innerHTML = TG.tabla(t("clustering_carteras.comparacion_de", { corte: TG.n(corte, 1) }),
      [t("clustering_carteras.col_cartera"), t("clustering_carteras.col_grupos"), "ENC", t("clustering_carteras.col_mayor"), t("clustering_carteras.col_dos"), "DR", t("clustering_carteras.col_corr"), t("clustering_carteras.col_silueta"), t("clustering_carteras.col_vol")], filas) +
      `<p>${esc(t("clustering_carteras.menos_div", { cartera: menor.cartera, enc: TG.n(menor.m.ENC, 2) }))}</p>`;
  }

  function pintar(datos) {
    const caja = document.getElementById("tg15-cuerpo");
    if (!datos || !datos.c13 || !datos.c04 || !C) { caja.innerHTML = `<p class="mut">${esc(t("tg15.sin_datos", { archivo: ARCHIVO }))}</p>`; return; }
    D = datos;
    const res = D.c13.resumen;
    let h = TG.kpis([
      [t("clustering_carteras.menos"), esc(res.menos_diversificada)], ["ENC", esc(TG.n(res.enc_menos_diversificada, 2))],
      [t("clustering_carteras.par"), esc(res.par_mas_parecido.join(" · "))], [t("clustering_carteras.distancia"), esc(TG.n(res.distancia_pesos_par, 3))]
    ]);
    h += `<p>${esc(D.c13.metodo.umbrales_lectura)}</p>`;
    let html = TG.seccion("h-resumen", t("tg15.resumen"), h, t("clustering_carteras.resumen_ayuda", { distancia: D.c13.metodo.distancia, enlace: D.c13.metodo.enlace }));

    const opc = D.c13.carteras.map((c, i) => `<option value="${i}">${esc(c.nombre)}</option>`).join("");
    const cortes = CORTES.map(c => `<option value="${c}"${c === D.c13.metodo.corte_principal ? " selected" : ""}>${esc(TG.n(c, 1))}</option>`).join("");
    html += TG.seccion("h-analizar", t("clustering_carteras.analizar"), `<div class="tg15-controles">
<label>${esc(t("clustering_carteras.col_cartera"))} <select id="cc-cartera">${opc}</select></label>
<label>${esc(t("clustering_carteras.corte"))} <select id="cc-corte">${cortes}</select></label>
<button type="button" class="primary" id="cc-enviar">${esc(t("clustering_carteras.enviar"))}</button>
<button type="button" id="cc-comparar">${esc(t("clustering_carteras.comparar"))}</button>
<button type="button" id="cc-descargar" disabled>${esc(t("clustering_carteras.descargar"))}</button></div>
<fieldset><legend>${esc(t("clustering_carteras.pesos"))}</legend><div class="tg15-pesos" id="cc-pesos"></div></fieldset>
<div id="cc-reporte" aria-live="polite"></div>`, t("clustering_carteras.analizar_ayuda"));
    html += TG.seccion("h-comparar", t("clustering_carteras.comparacion"), `<div id="cc-comparacion"></div>`, t("clustering_carteras.comparacion_ayuda"));
    caja.innerHTML = html;

    document.getElementById("cc-cartera").addEventListener("change", cargarPesos);
    document.getElementById("cc-enviar").addEventListener("click", enviar);
    document.getElementById("cc-comparar").addEventListener("click", comparar);
    document.getElementById("cc-corte").addEventListener("change", comparar);
    document.getElementById("cc-descargar").addEventListener("click", () => {
      if (ultimo) TG.descargar(`reporte_clustering_${ultimo.r.cartera.replace(/[^A-Za-z0-9]+/g, "_")}.txt`, textoReporte(ultimo.r, ultimo.lect, D.c13.aviso));
    });
    cargarPesos();
    enviar();
    comparar();
  }

  EIA.modulo({
    id: "clustering_carteras",
    async cargar() {
      const [c13, c04] = await EIA.todos([EIA.datos(ARCHIVO, { modo: "real" }).catch(() => null), EIA.datos(ARCHIVO_MATRIZ, { modo: "real" }).catch(() => null)]);
      return { c13, c04 };
    },
    pintar
  });
})(typeof window !== "undefined" ? window : globalThis);
