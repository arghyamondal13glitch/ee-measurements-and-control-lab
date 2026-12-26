"""Series RLC frequency-response & resonance analyzer (Network Theory)."""

from __future__ import annotations

import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def analyze_series_rlc(r_ohm: float = 20.0, l_h: float = 0.05, c_f: float = 20e-6) -> dict[str, float]:
    out = Path(__file__).resolve().parent / "outputs"
    out.mkdir(parents=True, exist_ok=True)

    f0 = 1.0 / (2.0 * np.pi * np.sqrt(l_h * c_f))
    q_factor = (1.0 / r_ohm) * np.sqrt(l_h / c_f)
    bandwidth_hz = f0 / q_factor

    freqs = np.logspace(np.log10(f0 / 10.0), np.log10(f0 * 10.0), 600)
    omega = 2.0 * np.pi * freqs
    z = r_ohm + 1j * (omega * l_h - 1.0 / (omega * c_f))
    h_mag_db = 20.0 * np.log10(np.abs(r_ohm / z))
    h_phase_deg = np.angle(r_ohm / z, deg=True)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True, constrained_layout=True)
    ax1.semilogx(freqs, h_mag_db, color="#003366", linewidth=1.8)
    ax1.axvline(f0, color="#c0392b", linestyle="--", linewidth=1.2, label=f"f0 = {f0:.2f} Hz")
    ax1.axhline(-3.0, color="gray", linestyle=":", linewidth=1.0, label="-3 dB")
    ax1.set_ylabel("Magnitude |Vr/Vs| (dB)")
    ax1.set_title(f"Series RLC Frequency Response (R={r_ohm} Ω, L={l_h*1e3:.1f} mH, C={c_f*1e6:.1f} µF)")
    ax1.legend()
    ax1.grid(True, which="both", alpha=0.3)

    ax2.semilogx(freqs, h_phase_deg, color="#16a085", linewidth=1.8)
    ax2.axvline(f0, color="#c0392b", linestyle="--", linewidth=1.2)
    ax2.set_xlabel("Frequency (Hz)")
    ax2.set_ylabel("Phase (deg)")
    ax2.grid(True, which="both", alpha=0.3)
    fig.savefig(out / "rlc_bode_response.png", dpi=150)
    plt.close(fig)

    metrics = {
        "R_ohm": r_ohm,
        "L_mH": l_h * 1e3,
        "C_uF": c_f * 1e6,
        "resonant_freq_Hz": float(f0),
        "Q_factor": float(q_factor),
        "bandwidth_Hz": float(bandwidth_hz),
    }
    with (out / "rlc_summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(metrics.keys()))
        w.writeheader()
        w.writerow(metrics)

    print("RLC analysis complete:", metrics)
    return metrics


if __name__ == "__main__":
    analyze_series_rlc()
