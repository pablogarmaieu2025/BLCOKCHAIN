"""Draw a labelled version of the flip-rate chart in docs/VEIL_EXPLAINED.md.

Synthetic ideal-projection model only (same maths as scripts/calibration.py).
Needs matplotlib, which is not a core dependency:

    python -m pip install matplotlib
    python scripts/plot_calibration.py
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from calibration import chi2_cdf_even, experiment  # noqa: E402

THRESHOLD = 0.6


def theory_curve(k, distances, threshold=THRESHOLD):
    """Analytic probability that projection flips the raw accept/reject decision."""
    out = []
    for d in distances:
        cdf = chi2_cdf_even(k * (threshold / d) ** 2, k)
        out.append(1 - cdf if d <= threshold else cdf)
    return out


def main():
    try:
        import matplotlib
        matplotlib.use("Agg")
        matplotlib.rcParams["svg.fonttype"] = "none"
        import matplotlib.pyplot as plt
    except ImportError:
        sys.exit("matplotlib is needed for the chart: python -m pip install matplotlib")

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "projection_flips.svg")
    args = parser.parse_args()

    distances = [0.40 + i * 0.0025 for i in range(161)]  # 0.40 to 0.80
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
    styles = {32: ("#9AA5B1", "--"), 64: ("#C8102E", "-"), 96: ("#0B1F3A", ":")}
    for k, (colour, line) in styles.items():
        label = f"{k} dimensions" + (" (what Veil uses)" if k == 64 else "")
        ax.plot(distances, [100 * p for p in theory_curve(k, distances)],
                color=colour, linestyle=line, linewidth=2.4 if k == 64 else 1.6, label=label)

    simulated = [r for r in experiment() if r["dimensions"] == 64]
    ax.scatter([r["distance"] for r in simulated], [100 * r["flip_rate"] for r in simulated],
               color="#C8102E", edgecolor="white", zorder=5, s=55,
               label="64 dims, simulated (50,000 draws each)")

    ax.axvline(THRESHOLD, color="#555", linewidth=1)
    ax.text(THRESHOLD + 0.004, 52, "match threshold 0.6", fontsize=9, color="#555")
    ax.text(0.405, 40, "raw rule says MATCH\n(flip = accept → reject)", fontsize=9, color="#333")
    ax.text(0.705, 40, "raw rule says NO MATCH\n(flip = reject → accept)", fontsize=9, color="#333")
    ax.set_xlabel("Distance between the two face templates before protection")
    ax.set_ylabel("Chance the protected match gives the opposite answer (%)")
    ax.set_title("Scrambling the template only changes decisions near the threshold", loc="left", fontsize=12)
    ax.set_ylim(0, 55)
    ax.set_xlim(0.40, 0.80)
    ax.grid(alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=9, loc="center left", bbox_to_anchor=(0.0, 0.47))
    fig.text(0.01, 0.01, "Synthetic ideal model (seed 20261126). Not real faces, not FAR/FRR.",
             fontsize=8, color="#777")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
