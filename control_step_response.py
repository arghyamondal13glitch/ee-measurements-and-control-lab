"""Second-order control-system unit step response analyzer."""

from __future__ import annotations

import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def second_order_step(t: np.ndarray, wn: float, zeta: float) -> np.ndarray:
    """Analytical unit step response for wn^2 / (s^2 + 2*zeta*wn*s + wn^2)."""
    if zeta < 1.0:
        wd = wn * np.sqrt(1.0 - zeta**2)
        phi = np.arccos(zeta)
        return 1.0 - (np.exp(-zeta * wn * t) / np.sqrt(1.0 - zeta**2)) * np.sin(wd * t + phi)
    if np.isclose(zeta, 1.0):
        return 1.0 - np.exp(-wn * t) * (1.0 + wn * t)
    s = np.sqrt(zeta**2 - 1.0)
    p1 = -wn * (zeta - s)
    p2 = -wn * (zeta + s)
    return 1.0 - (p2 * np.exp(p1 * t) - p1 * np.exp(p2 * t)) / (p2 - p1)


def run_step_sweep(wn: float = 4.0) -> list[dict[str, float]]:
    out = Path(__file__).resolve().parent / "outputs"
    out.mkdir(parents=True, exist_ok=True)

    t = np.linspace(0.0, 5.0, 1000)
    zetas = [0.2, 0.5, 0.707, 1.0, 1.5]
    rows: list[dict[str, float]] = []

    fig, ax = plt.subplots(figsize=(8.2, 4.6), constrained_layout=True)
    for z in zetas:
        y = second_order_step(t, wn, z)
        ax.plot(t, y, linewidth=1.8, label=f"ζ = {z}")
        overshoot_pct = max(0.0, (float(np.max(y)) - 1.0) * 100.0)
        # 2% settling time
        outside = np.where(np.abs(y - 1.0) > 0.02)[0]
        ts_2pct = float(t[outside[-1]]) if len(outside) else 0.0
        # 10%-90% rise time
        idx10 = np.where(y >= 0.1)[0]
        idx90 = np.where(y >= 0.9)[0]
        tr = float(t[idx90[0]] - t[idx10[0]]) if len(idx10) and len(idx90) else 0.0
        rows.append(
            {
                "zeta": z,
                "wn_rad_s": wn,
                "rise_time_10_90_s": round(tr, 4),
                "overshoot_pct": round(overshoot_pct, 2),
                "settling_time_2pct_s": round(ts_2pct, 4),
            }
        )

    ax.axhline(1.0, color="black", linestyle="--", linewidth=0.9)
    ax.axhspan(0.98, 1.02, color="gray", alpha=0.12, label="±2% band")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude y(t)")
    ax.set_title(f"Second-Order Unit Step Response Sweep (ωn = {wn:.1f} rad/s)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.savefig(out / "step_response_sweep.png", dpi=150)
    plt.close(fig)

    with (out / "step_metrics.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print("Step-response sweep complete:")
    for r in rows:
        print(" ", r)
    return rows


if __name__ == "__main__":
    run_step_sweep()
