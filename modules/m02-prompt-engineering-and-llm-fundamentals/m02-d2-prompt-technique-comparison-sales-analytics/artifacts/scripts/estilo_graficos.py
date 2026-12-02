"""Estilo único para todos os gráficos (paleta categórica validada, marcas finas, grade discreta)."""
import matplotlib.pyplot as plt
from matplotlib import font_manager

C = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]


def aplicar_estilo():
    nomes = {f.name for f in font_manager.fontManager.ttflist}
    plt.rcParams.update({
        "font.family": "Inter" if "Inter" in nomes else "DejaVu Sans",
        "font.size": 9, "axes.edgecolor": "#c3c2b7", "axes.labelcolor": "#52514e",
        "xtick.color": "#52514e", "ytick.color": "#52514e", "axes.spines.top": False,
        "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y",
        "grid.color": "#ecebe7", "grid.linewidth": 0.8, "figure.facecolor": "white",
        "axes.facecolor": "white", "savefig.dpi": 200, "axes.axisbelow": True,
        "axes.formatter.use_locale": False,
    })


def finalizar(fig, axs, caminho, titulo):
    fig.suptitle(titulo, x=0.01, ha="left", fontsize=11, fontweight="semibold", color="#0b0b0b")
    fig.tight_layout(rect=(0, 0, 0.93, 0.94))
    fig.savefig(caminho, bbox_inches="tight")
    plt.close(fig)
