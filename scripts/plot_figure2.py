from pathlib import Path
import csv
from collections import Counter
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "figure2_observations.csv"
OUTPUT = ROOT / "outputs" / "figure2_python.png"
STYLES = {0: ("o", "#0072B2"), 1: ("^", "#D55E00"),
          2: ("s", "#009E73"), 3: ("D", "#CC79A7")}

def main():
    with INPUT.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 225 and len({r["Video"] for r in rows}) == 225
    assert Counter(int(r["regime"]) for r in rows) == {0: 68, 1: 67, 2: 73, 3: 17}
    fig, ax = plt.subplots(figsize=(8, 5.4), layout="constrained")
    for regime, (marker, color) in STYLES.items():
        subset = [r for r in rows if int(r["regime"]) == regime]
        ax.scatter([float(r["R0"]) for r in subset],
                   [float(r["pa"]) for r in subset],
                   marker=marker, color=color, s=28, label=str(regime))
    ax.set(xlabel="R0 (µm)", ylabel="pa (kPa)")
    ax.legend(title="regime", frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, dpi=180)
    plt.close(fig)

if __name__ == "__main__":
    main()
