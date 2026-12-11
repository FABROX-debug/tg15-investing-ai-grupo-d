"""Utilidades comunes de los módulos TG15: rendimientos, distancia de correlación y redondeo."""
import numpy as np

VENTANA_SESIONES = 252  # un año bursátil


def rendimientos(panel, ventana=VENTANA_SESIONES):
    """Rendimientos logarítmicos diarios de las últimas `ventana` sesiones (sin huecos)."""
    r = np.log(panel / panel.shift(1)).iloc[1:]
    return r.iloc[-ventana:].dropna(axis=0, how="any")


def distancia_correlacion(corr):
    """d = sqrt(2 (1 - rho)): 0 si se mueven igual, 2 si se mueven al revés."""
    return np.sqrt(np.clip(2.0 * (1.0 - np.asarray(corr, dtype=float)), 0.0, None))


def r(x, d=4):
    """Redondeo seguro para JSON (sin NaN ni infinitos)."""
    if x is None:
        return None
    x = float(x)
    if not np.isfinite(x):
        return None
    return round(x, d)
