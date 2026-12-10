/* Clustering de carteras (clustering_carteras.html) — TG15 Grupo D. Lee data_real/13_clustering_carteras.json (siempre datos reales del pipeline del grupo).
   Estructura del módulo de referencia (js/clasificacion.js): modelo de vista puro + pintado + EIA.modulo. */
(function (global) {
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "13_clustering_carteras.json";

  if (typeof module !== "undefined" && module.exports) module.exports = { ARCHIVO };
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc;

  function pintar(d) {
    const caja = document.getElementById("contenido");
    if (!d) { caja.innerHTML = `<p class="mut">${esc(t("tg15.sin_datos", { archivo: ARCHIVO }))}</p>`; return; }
    caja.innerHTML = `<p class="mut">${esc(t("tg15.en_construccion"))}</p>`;
  }

  EIA.modulo({
    id: "clustering_carteras",
    cargar: () => EIA.datos(ARCHIVO, { modo: "real" }).catch(() => null),
    pintar
  });
})(typeof window !== "undefined" ? window : globalThis);
