# EJERCICIO 4: Imagina que trabajas en una empresa que quiere reducir su consumo de energía en sus
# oficinas. Te han pedido que diseñes un sistema basado en IoT que permita controlar en tiempo real las
# condiciones internas de los edificios (temperatura, ocupación, luz, etc.) y automatizar la eficiencia
# energética.
# Esquema Visual: Crea un diagrama que muestre cómo se conecta todo el sistema (sensores, plataforma
# centralizada, usuarios).

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # solo guardamos la imagen, no hace falta ventana
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

HERE = Path(__file__).parent
OUT = HERE / "ej4_diagrama.png"


def box(ax, x, y, w, h, text, color):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc=color, ec="black", lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=10)


def arrow(ax, x1, y1, x2, y2, label="", both=False):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="<->" if both else "->", lw=1.4))
    if label:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.15, label, ha="center", fontsize=8.5, style="italic")


def dibujar():
    fig, ax = plt.subplots(figsize=(11, 6.2))
    ax.set_xlim(0, 11); ax.set_ylim(0, 6.2); ax.axis("off")

    # sensores de cada planta -> gateway
    ax.text(1.2, 5.85, "SENSORES (cada planta)", ha="center", fontsize=10, weight="bold")
    sensores = ["Ocupación (PIR)", "Temperatura\ny humedad", "Luz (luxómetro)", "CO2", "Contador\neléctrico"]
    for i, s in enumerate(sensores):
        box(ax, 0.2, 4.9 - i * 1.05, 2.0, 0.75, s, "#dbeafe")
        arrow(ax, 2.25, 5.27 - i * 1.05, 3.4, 3.1)
    box(ax, 3.4, 2.6, 1.8, 1.0, "Gateway\nde planta", "#fde68a")

    # gateway -> nube -> actuadores
    arrow(ax, 5.25, 3.1, 6.3, 3.1, "Wi-Fi / MQTT")
    box(ax, 6.3, 2.2, 2.2, 1.8, "Plataforma\ncentral en la nube\n(BMS: datos,\nreglas, IA)", "#bbf7d0")
    box(ax, 3.4, 0.3, 1.8, 0.9, "Actuadores:\nluces, clima,\nenchufes", "#fecaca")
    arrow(ax, 6.3, 2.4, 5.25, 0.8, "órdenes")

    # usuarios
    box(ax, 9.0, 4.3, 1.8, 0.9, "Panel web\n(mantenimiento)", "#e9d5ff")
    box(ax, 9.0, 2.65, 1.8, 0.9, "App móvil\n(empleados)", "#e9d5ff")
    box(ax, 9.0, 1.0, 1.8, 0.9, "Alertas\n(email / push)", "#e9d5ff")
    arrow(ax, 8.55, 3.6, 9.0, 4.7, both=True)
    arrow(ax, 8.55, 3.1, 9.0, 3.1, both=True)
    arrow(ax, 8.55, 2.5, 9.0, 1.45)

    ax.text(5.5, 5.9, "Sistema IoT de eficiencia energética de la oficina", ha="center", fontsize=12, weight="bold")
    return fig


def main():
    fig = dibujar()
    fig.tight_layout()
    fig.savefig(OUT, dpi=150)
    print(f"Diagram saved in {OUT.name}, go take a look :)")


if __name__ == "__main__":
    main()
