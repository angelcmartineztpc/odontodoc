"""Convierte un logotipo (PNG/JPG, con o sin transparencia) a SVG vectorial en blanco y negro.

Uso:  python3 vectorizar_logo.py entrada.png salida.svg
Requiere: pip install potracer pillow numpy   (y rsvg-convert opcional para previsualizar)

Pasos: 1) quita la transparencia sobre fondo blanco, 2) escala x4 para
suavizar los bordes, 3) binariza (umbral 128), 4) traza los contornos con
Potrace (curvas Bézier), 5) escribe un SVG con una sola ruta negra.
"""
import sys
import numpy as np
import potrace
from PIL import Image

def vectorizar(entrada, salida, escala=4, umbral=128):
    im = Image.open(entrada).convert("RGBA")
    fondo = Image.new("RGBA", im.size, (255, 255, 255, 255))
    fondo.alpha_composite(im)
    gris = fondo.convert("L")
    gris = gris.resize((gris.width * escala, gris.height * escala), Image.LANCZOS)
    a = np.array(gris)
    bitmap = potrace.Bitmap(a >= umbral)
    trazo = bitmap.trace(turdsize=4, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
                         alphamax=1.0, opticurve=True, opttolerance=0.2)
    p = lambda pt: f"{pt.x:.2f},{pt.y:.2f}"
    rutas = []
    for curva in trazo:
        d = ["M" + p(curva.start_point)]
        for seg in curva.segments:
            if seg.is_corner:
                d.append("L" + p(seg.c) + "L" + p(seg.end_point))
            else:
                d.append("C" + p(seg.c1) + " " + p(seg.c2) + " " + p(seg.end_point))
        d.append("Z")
        rutas.append("".join(d))
    H, W = a.shape
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<rect width="100%" height="100%" fill="#ffffff"/>'
           f'<path fill="#000000" fill-rule="evenodd" d="{" ".join(rutas)}"/></svg>')
    with open(salida, "w") as f:
        f.write(svg)
    return len(rutas), W, H

if __name__ == "__main__":
    n, w, h = vectorizar(sys.argv[1], sys.argv[2])
    print(f"SVG escrito: {sys.argv[2]} ({n} trazos, viewBox {w}x{h})")
