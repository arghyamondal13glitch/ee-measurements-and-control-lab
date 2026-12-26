"""Simplified trapezoidal speed-time curve estimator (Electric Traction)."""

from __future__ import annotations

import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def compute_trapezoidal_curve(
    distance_km: float = 2.0,
    total_time_s: float = 150.0,
    accel_kmph_s: float = 2.0,
    brake_kmph_s: float = 3.0,
) -> dict[str, float]:
    """Solve quadratic for maximum speed Vm (km/h) of a trapezoidal run."""
    out = Path(__file__).resolve().parent / "outputs"
    out.mkdir(parents=True, exist_ok=True)

    # Distance D (km) = (1/3600) * [Vm * T - 0.5 * Vm^2 * (1/alpha + 1/beta)]
    k = 0.5 * (1.0 / accel_kmph_s + 1.0 / brake_kmph_s)
    # k * Vm^2 - T * Vm + 3600 * D = 0
    disc = total_time_s**2 - 4.0 * k * (3600.0 * distance_km)
    if disc < 0:
        raise ValueError("Requested distance cannot be achieved within total_time_s.")
    vm = (total_time_s - np.sqrt(disc)) / (2.0 * k)
    t1 = vm / accel_kmph_s
    t3 = vm / brake_kmph_s
    t2 = total_time_s - t1 - t3

    t_pts = np.array([0.0, t1, t1 + t2, total_time_s])
    v_pts = np.array([0.0, vm, vm, 0.0])
    verified_dist_km = float(np.trapezoid(v_pts, t_pts) / 3600.0)
    avg_speed_kmph = distance_km / (total_time_s / 3600.0)

    fig, ax = plt.subplots(figsize=(8.0, 4.2), constrained_layout=True)
    ax.plot(t_pts, v_pts, color="#003366", linewidth=2.2, marker="o")
    ax.fill_between(t_pts, v_pts, color="#3498db", alpha=0.18)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Speed (km/h)")
    ax.set_title(
        f"Trapezoidal Electric Traction Run ({distance_km:.2f} km in {total_time_s:.0f} s)"
    )
    ax.grid(True, alpha=0.3)
    ax.annotate(
        f"Vm = {vm:.2f} km/h\nt1={t1:.1f}s, t2={t2:.1f}s, t3={t3:.1f}s",
        xy=(t1 + t2 / 2.0, vm),
        xytext=(t1 + t2 / 2.0, vm * 0.65),
        ha="center",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#003366"),
    )
    fig.savefig(out / "traction_speed_time.png", dpi=150)
    plt.close(fig)

    summary = {
        "target_distance_km": distance_km,
        "verified_distance_km": round(verified_dist_km, 5),
        "total_time_s": total_time_s,
        "accel_kmph_s": accel_kmph_s,
        "brake_kmph_s": brake_kmph_s,
        "max_speed_kmph": round(float(vm), 3),
        "avg_speed_kmph": round(float(avg_speed_kmph), 3),
        "t_accel_s": round(float(t1), 2),
        "t_coast_const_s": round(float(t2), 2),
        "t_brake_s": round(float(t3), 2),
    }
    with (out / "traction_summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(summary.keys()))
        w.writeheader()
        w.writerow(summary)

    print("Traction curve complete:", summary)
    return summary


if __name__ == "__main__":
    compute_trapezoidal_curve()
