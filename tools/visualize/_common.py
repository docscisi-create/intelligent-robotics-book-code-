import os, sys, importlib.util, runpy
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
GIFS = os.path.join(ROOT, "docs", "visualizations")
os.makedirs(GIFS, exist_ok=True)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"figure.facecolor": "#0f1720", "axes.facecolor": "#0b1118", "axes.edgecolor": "#5b6b7c",
                     "axes.labelcolor": "#d6e2ee", "xtick.color": "#9fb3c8", "ytick.color": "#9fb3c8",
                     "text.color": "#e6edf3", "axes.titlecolor": "#e7c66b", "font.size": 10, "axes.grid": True,
                     "grid.color": "#22303d", "grid.alpha": 0.8})


def load_module(rel_path, name):
    """Import one of the book's programs as a module without running its __main__ block."""
    path = os.path.join(ROOT, rel_path)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_script(rel_path):
    """Run a script-style program and return its global variables (its prints still appear)."""
    return runpy.run_path(os.path.join(ROOT, rel_path), run_name="__notmain__")
