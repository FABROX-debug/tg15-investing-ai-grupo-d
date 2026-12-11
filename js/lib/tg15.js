/* Utilidades comunes de las páginas TG15 del Grupo D: tablas accesibles, cifras, gráficos SVG simples y estados con
   palabra además de color. Todo dato que viene de un JSON pasa por EIA.esc antes de insertarse. */
(function (global) {
  "use strict";
  const TG = {};
  const E = () => global.EIA;
  const esc = s => E().esc(s);

  /** Número con d decimales en el formato del idioma; «—» si no hay dato. */
  TG.n = (x, d = 2) => (x === null || x === undefined || !Number.isFinite(Number(x)) ? "—" : E().fmt.num(x, d));
  /** x en puntos porcentuales («12,5» → «12,5 %»). */
  TG.pct = (x, d = 1) => (x === null || x === undefined || !Number.isFinite(Number(x)) ? "—" : E().fmt.pct(x, d, { signo: false }));
  /** Porcentaje con signo (mejoras y caídas). */
  TG.pctSigno = (x, d = 1) => (x === null || x === undefined || !Number.isFinite(Number(x)) ? "—" : E().fmt.pct(x, d));

  /** Tabla con encabezados de columna y título. celdas: matriz de HTML YA escapado. */
  TG.tabla = function (titulo, encabezados, filas, op) {
    const o = op || {};
    return `<div class="tg15-tabla" role="region" tabindex="0" aria-label="${esc(titulo)}"><table${o.id ? ` id="${o.id}"` : ""}>` +
      `<caption>${esc(titulo)}</caption><thead><tr>${encabezados.map(h => `<th scope="col">${esc(h)}</th>`).join("")}</tr></thead>` +
      `<tbody>${filas.map(f => `<tr${f.clase ? ` class="${f.clase}"` : ""}>${(f.celdas || f).map((c, i) => (i === 0 ? `<th scope="row">${c}</th>` : `<td>${c}</td>`)).join("")}</tr>`).join("")}</tbody></table></div>`;
  };

  /** Bloque de cifras clave: [[rótulo, valor HTML], ...]. */
  TG.kpis = pares => `<dl class="tg15-kpis">${pares.map(([r, v]) => `<div><dt>${esc(r)}</dt><dd>${v}</dd></div>`).join("")}</dl>`;

  /** SUBE ▲ / BAJA ▼ siempre con palabra y símbolo. */
  TG.direccion = d => (d === "SUBE" ? `<span class="chip chip-up">${esc(E().t("datos.senal.SUBE"))} ▲</span>`
    : d === "BAJA" ? `<span class="chip chip-dn">${esc(E().t("datos.senal.BAJA"))} ▼</span>` : `<span class="mut">—</span>`);

  /** Estado con palabra y símbolo: bueno | medio | alerta | info. */
  TG.estado = (nivel, texto) => {
    const sim = { bueno: "●", medio: "◐", alerta: "▲", info: "○" }[nivel] || "○";
    return `<span class="tg15-estado tg15-${nivel}"><span aria-hidden="true">${sim}</span> ${esc(texto)}</span>`;
  };

  /** Sí / No con palabra. */
  TG.siNo = v => TG.estado(v ? "bueno" : "alerta", E().t(v ? "tg15.si" : "tg15.no"));

  /** Barras horizontales SVG con una línea de referencia. items: [{etiqueta, valor, destacado}]. */
  TG.barras = function (items, op) {
    const o = Object.assign({ min: 0, max: 1, ref: null, ancho: 560, fila: 22, dec: 3, titulo: "" }, op || {});
    const izq = 70, der = 60, util = o.ancho - izq - der, alto = items.length * o.fila + 24;
    const x = v => izq + (Math.max(o.min, Math.min(o.max, v)) - o.min) / (o.max - o.min) * util;
    const filas = items.map((it, i) => {
      const y = 8 + i * o.fila, x0 = x(Math.max(o.min, Math.min(0, o.max))), x1 = x(it.valor);
      return `<text x="${izq - 6}" y="${y + 14}" text-anchor="end" class="tg15-eje${it.destacado ? " tg15-fuerte" : ""}">${esc(it.etiqueta)}</text>` +
        `<rect x="${Math.min(x0, x1)}" y="${y + 3}" width="${Math.max(1, Math.abs(x1 - x0))}" height="${o.fila - 8}" class="${it.clase || "tg15-barra"}"></rect>` +
        `<text x="${Math.max(x0, x1) + 4}" y="${y + 14}" class="tg15-eje">${esc(TG.n(it.valor, o.dec))}</text>`;
    }).join("");
    const ref = o.ref === null ? "" : `<line x1="${x(o.ref)}" x2="${x(o.ref)}" y1="4" y2="${alto - 16}" class="tg15-ref"></line>` +
      `<text x="${x(o.ref)}" y="${alto - 4}" text-anchor="middle" class="tg15-eje">${esc(o.refTexto || TG.n(o.ref, 2))}</text>`;
    return `<svg class="tg15-svg" viewBox="0 0 ${o.ancho} ${alto}" role="img" aria-label="${esc(o.titulo)}">${filas}${ref}</svg>`;
  };

  /** Dendrograma SVG desde icoord/dcoord (formato de scipy). hojas: etiquetas en orden. */
  TG.dendrograma = function (ic, dc, hojas, op) {
    const o = Object.assign({ ancho: 640, alto: 300, corte: null, titulo: "", destacar: [] }, op || {});
    const maxX = 10 * hojas.length, maxY = Math.max(...dc.flat(), o.corte || 0) * 1.05 || 1;
    const sx = v => 30 + v / maxX * (o.ancho - 40), sy = v => o.alto - 60 - v / maxY * (o.alto - 80);
    const lineas = ic.map((xs, k) => `<polyline points="${xs.map((xv, j) => `${sx(xv).toFixed(1)},${sy(dc[k][j]).toFixed(1)}`).join(" ")}" class="tg15-rama"></polyline>`).join("");
    const etiquetas = hojas.map((h, i) => `<text x="${sx(5 + 10 * i)}" y="${o.alto - 52}" transform="rotate(-60 ${sx(5 + 10 * i)} ${o.alto - 52})" text-anchor="end" class="tg15-eje${o.destacar.includes(h) ? " tg15-fuerte" : ""}">${esc(h)}</text>`).join("");
    const corte = o.corte === null ? "" : `<line x1="30" x2="${o.ancho - 10}" y1="${sy(o.corte)}" y2="${sy(o.corte)}" class="tg15-ref"></line>`;
    return `<svg class="tg15-svg" viewBox="0 0 ${o.ancho} ${o.alto}" role="img" aria-label="${esc(o.titulo)}">${lineas}${corte}${etiquetas}</svg>`;
  };

  /** Contenedor de sección con título h2. */
  TG.seccion = (id, titulo, html, ayuda) => `<section class="card" aria-labelledby="${id}"><h2 id="${id}">${esc(titulo)}</h2>${ayuda ? `<p class="mut">${esc(ayuda)}</p>` : ""}${html}</section>`;

  /** Descarga de un texto como archivo (.txt). */
  TG.descargar = function (nombre, texto) {
    const b = new Blob([texto], { type: "text/plain;charset=utf-8" }), a = document.createElement("a");
    a.href = URL.createObjectURL(b); a.download = nombre; document.body.appendChild(a); a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 0);
  };

  global.TG15 = TG;
  if (typeof module !== "undefined" && module.exports) module.exports = TG;
})(typeof window !== "undefined" ? window : globalThis);
