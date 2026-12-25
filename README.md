# Endgame Time Forensics

Analyzes how clock pressure in chess endgames correlates with evaluation drops, combining Python data analysis with a C++ material evaluator.

## Repository Layout
- `data/endgames.csv`: Sample endgame positions, remaining clock seconds, and centipawn swings.
- `src/forensics.py`: Computes average centipawn loss under time pressure (`<= 15s` vs `> 15s`).
- `src/make_chart.py`: Generates `docs/pressure_loss.png` (run locally if you want the image committed).
- `cpp/material_eval.cpp`: Fast C++ evaluator for FEN piece-placement strings.
- `docs/methodology.md`: Metric definitions and limitations.

## Quick Start
```bash
pip install -r requirements.txt
python src/forensics.py
g++ -O2 cpp/material_eval.cpp -o material_eval && ./material_eval
