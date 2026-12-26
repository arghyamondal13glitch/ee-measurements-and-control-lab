# EE Measurements, Networks, Control & Electric Traction Lab Toolkit

A lightweight, pure-Python (`NumPy` + `Matplotlib`) teaching and verification toolkit aligned with core **Electrical Engineering** diploma and undergraduate coursework:

- **Network Theory** — Series RLC impedance, resonance, Q-factor, bandwidth, and Bode magnitude/phase plots.
- **Control Systems** — Second-order step-response sweep across underdamped, critically damped, and overdamped regimes with analytical time-domain specs.
- **Electrical Measurements & Instrumentation** — Voltmeter loading-effect error and root-sum-square (RSS) uncertainty propagation calculator.
- **Electric Traction** — Simplified trapezoidal speed–time curve estimator (acceleration, free-running, braking, average/crest speed, and distance verification).

---

## Scripts

| Script | Course / Domain | Outputs (`outputs/`) |
|---|---|---|
| `rlc_network_analyzer.py` | Network Theory | `rlc_bode_response.png`, `rlc_summary.csv` |
| `control_step_response.py` | Control Systems | `step_response_sweep.png`, `step_metrics.csv` |
| `measurement_uncertainty_calc.py` | Electrical Measurements Lab | `loading_error_curve.png`, `uncertainty_summary.csv` |
| `traction_speed_time_curve.py` | Electric Traction | `traction_speed_time.png`, `traction_summary.csv` |

---

## Quick Start

```bash
pip install -r requirements.txt
python rlc_network_analyzer.py
python control_step_response.py
python measurement_uncertainty_calc.py
python traction_speed_time_curve.py
```

---

## Author

**Arghya Mondal** — Lecturer, Dept. of Electrical Engineering (Diploma), Kingston Polytechnic College (KEI)  
[LinkedIn](https://www.linkedin.com/in/arghyamonelecengg) · arghyamondal13@gmail.com
