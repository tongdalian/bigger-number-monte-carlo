# CLAUDE.md

## Project

Monte Carlo simulation to estimate $\mathbb{E}[X_\tau] = 2 - e/2$ — the expected value of the first increasing draw in a sequence of i.i.d. Uniform(0,1) random variables.

## Commands

```bash
# Run the simulation
python monte_carlo_expect.py

# With a specific conda environment
conda activate py310
python monte_carlo_expect.py
```

## Architecture

Single-file Python script (`monte_carlo_expect.py`):
- `single_experiment()` — draw until current > previous, return final value
- `run_cumulative_simulation()` — cumulative trials with progress bar, returns dict of {N: average}
- `save_csv()` — export results to CSV
- `plot_results()` — semilogx convergence plot with theoretical reference line

## Dependencies

- Python 3.10+
- matplotlib
- Standard library: random, math, csv, sys
