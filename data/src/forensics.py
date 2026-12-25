import csv
from pathlib import Path


def summarize_pressure(csv_path: str, threshold_sec: float = 15.0) -> dict[str, float]:
    under_pressure = []
    comfortable = []

    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            clock = float(row["clock_sec"])
            swing = abs(float(row["eval_swing_cp"]))
            if clock <= threshold_sec:
                under_pressure.append(swing)
            else:
                comfortable.append(swing)

    avg_pressure = sum(under_pressure) / len(under_pressure) if under_pressure else 0.0
    avg_comfort = sum(comfortable) / len(comfortable) if comfortable else 0.0
    return {
        "avg_swing_under_pressure_cp": round(avg_pressure, 2),
        "avg_swing_comfortable_cp": round(avg_comfort, 2),
        "delta_cp": round(avg_pressure - avg_comfort, 2),
    }


if __name__ == "__main__":
    path = Path("data/endgames.csv")
    print(summarize_pressure(str(path)))
