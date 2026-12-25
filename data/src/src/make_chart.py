import csv
from pathlib import Path
import matplotlib.pyplot as plt


def main() -> None:
    clocks, swings = [], []
    with open(Path("data/endgames.csv"), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            clocks.append(float(row["clock_sec"]))
            swings.append(abs(float(row["eval_swing_cp"])))

    plt.figure(figsize=(7, 4))
    plt.scatter(clocks, swings)
    plt.axvline(15, linestyle="--", linewidth=1)
    plt.xlabel("Remaining Clock (seconds)")
    plt.ylabel("|Eval Swing| (centipawns)")
    plt.title("Endgame Error Magnitude vs. Clock")
    plt.tight_layout()
    out = Path("docs/pressure_loss.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out, dpi=150)


if __name__ == "__main__":
    main()
