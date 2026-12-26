"""Electrical measurements loading-error & RSS uncertainty propagation tool."""

from __future__ import annotations

import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def run_measurement_analysis() -> dict[str, float]:
    out = Path(__file__).resolve().parent / "outputs"
    out.mkdir(parents=True, exist_ok=True)

    # 1. Voltmeter loading effect across source Thevenin resistance R_th
    r_th = np.logspace(1, 5, 400)  # 10 ohm to 100 kohm
    r_meters = {
        "Analog 100 kΩ": 100e3,
        "Analog 1 MΩ": 1e6,
        "DMM 10 MΩ": 10e6,
    }
    fig, ax = plt.subplots(figsize=(8.0, 4.4), constrained_layout=True)
    for label, rm in r_meters.items():
        # Relative error (%) = (V_meas - V_true) / V_true * 100
        err_pct = (rm / (rm + r_th) - 1.0) * 100.0
        ax.semilogx(r_th, np.abs(err_pct), linewidth=1.8, label=label)
    ax.axhline(1.0, color="#c0392b", linestyle="--", linewidth=1.0, label="1% tolerance limit")
    ax.set_xlabel("Source Resistance R_th (Ω)")
    ax.set_ylabel("Absolute Loading Error (%)")
    ax.set_title("Voltmeter Loading Error vs. Source Impedance")
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)
    fig.savefig(out / "loading_error_curve.png", dpi=150)
    plt.close(fig)

    # 2. RSS uncertainty propagation for DC Power P = V * I
    v_val, u_v = 230.0, 1.15   # 0.5% class voltmeter reading (V)
    i_val, u_i = 4.50, 0.045   # 1.0% class ammeter reading (A)
    p_val = v_val * i_val
    rel_u_p = float(np.hypot(u_v / v_val, u_i / i_val))
    abs_u_p = p_val * rel_u_p

    summary = {
        "voltage_V": v_val,
        "u_voltage_V": u_v,
        "current_A": i_val,
        "u_current_A": u_i,
        "power_W": round(p_val, 3),
        "combined_uncertainty_W": round(abs_u_p, 3),
        "relative_uncertainty_pct": round(rel_u_p * 100.0, 3),
    }
    with (out / "uncertainty_summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(summary.keys()))
        w.writeheader()
        w.writerow(summary)

    print("Measurement uncertainty analysis complete:", summary)
    return summary


if __name__ == "__main__":
    run_measurement_analysis()
