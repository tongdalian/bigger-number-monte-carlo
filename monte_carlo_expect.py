#!/usr/bin/env python3
"""
Monte Carlo simulation: Expected value of the final number drawn.

Problem:
  Random numbers are drawn uniformly from [0,1]. Draw x1, x2, x3, ...
  sequentially. Stop when xn > x_(n-1) (current number exceeds previous).
  Find the expected value of xn.

Theoretical answer:  2 - e/2  ≈  0.6408590857704774
"""

import random
import math
import csv
import sys
import matplotlib
matplotlib.use('Agg')  # non-interactive backend for headless environments
import matplotlib.pyplot as plt

# ============================================================
# Constants
# ============================================================

# Generate all round-number checkpoints: 整十, 整百, 整千, 整万, 十万
N_VALUES = (
    list(range(10, 100, 10))          # 10, 20, ..., 90
    + list(range(100, 1000, 100))     # 100, 200, ..., 900
    + list(range(1000, 10000, 1000))  # 1000, 2000, ..., 9000
    + list(range(10000, 100000, 10000))  # 10000, 20000, ..., 90000
    + list(range(100000, 1000000, 100000))
    + [1000000]                         # 十万
)

THEORETICAL = 2.0 - math.e / 2.0  # = 2 - e/2 ≈ 0.640859

RANDOM_SEED = 42  # for reproducibility


# ============================================================
# Single experiment
# ============================================================

def single_experiment():
    """
    Run one Monte Carlo experiment.

    Draw x1, x2, ... from Uniform[0,1] until a draw exceeds the
    previous one. Return the final (stopping) value.

    Returns
    -------
    float
        The xn that caused the stop (xn > x_{n-1}).
    """
    prev = random.random()  # x1
    while True:
        curr = random.random()
        if curr > prev:
            return curr
        prev = curr


# ============================================================
# Cumulative simulation with progress bar
# ============================================================

def run_cumulative_simulation(n_values, seed=None):
    """
    Run experiments cumulatively: generate max(n_values) experiments
    once, then compute cumulative averages at each N in n_values.

    Shows a simple progress bar and reports results at each
    checkpoint as they are reached.

    Parameters
    ----------
    n_values : list of int
        Trial counts at which to report averages.
    seed : int or None
        Random seed for reproducibility.

    Returns
    -------
    dict
        {N: cumulative_average_of_first_N_experiments}
    """
    if seed is not None:
        random.seed(seed)

    n_max = max(n_values)
    n_sorted = sorted(n_values)
    averages = {}

    cumulative_sum = 0.0
    next_checkpoint_idx = 0

    print(f"Running {n_max} Monte Carlo experiments...\n")
    bar_width = 50  # width of the progress bar in characters

    for i in range(1, n_max + 1):
        # Run one experiment
        cumulative_sum += single_experiment()

        # Check if we've hit a checkpoint
        if next_checkpoint_idx < len(n_sorted) and i == n_sorted[next_checkpoint_idx]:
            n = i
            avg = cumulative_sum / n
            averages[n] = avg
            err = abs(avg - THEORETICAL)

            # Print result for this checkpoint
            print(f"  N = {n:>6}  |  Estimate = {avg:.8f}  |  Error = {err:.8f}")

            next_checkpoint_idx += 1

        # Update progress bar every 1% of progress
        if i % max(1, n_max // 100) == 0 or i == n_max:
            pct = i / n_max
            filled = int(bar_width * pct)
            bar = '█' * filled + '░' * (bar_width - filled)
            sys.stdout.write(f'\r  [{bar}] {pct*100:.0f}%  ({i}/{n_max})')
            sys.stdout.flush()

    sys.stdout.write('\n')
    sys.stdout.flush()
    print("\nSimulation complete!\n")

    return averages


# ============================================================
# CSV output
# ============================================================

def save_csv(averages, theoretical, filename='monte_carlo_results.csv'):
    """
    Save the results to a CSV file.

    Parameters
    ----------
    averages : dict
        {N: cumulative_average}
    theoretical : float
        Known theoretical value.
    filename : str
        Output CSV filename.
    """
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['N', 'Estimate', 'Error', 'Theoretical'])
        for n in sorted(averages.keys()):
            est = averages[n]
            err = abs(est - theoretical)
            writer.writerow([n, f'{est:.8f}', f'{err:.8f}', f'{theoretical:.8f}'])
    print(f"Results saved to '{filename}'")


# ============================================================
# Console output
# ============================================================

def print_table(averages, theoretical):
    """
    Print a formatted table of results.

    Parameters
    ----------
    averages : dict
        {N: cumulative_average}
    theoretical : float
        Known theoretical value.
    """
    print(f"Theoretical value:  2 - e/2 = {theoretical:.12f}")
    print(f"Expected draws/experiment:  e ≈ {math.e:.6f}")
    print(f"Actual trials run:         {max(averages.keys())}")
    print()
    print(f"{'N':>6}  {'Estimate':>12}  {'Error':>12}")
    print("-" * 36)
    for n in sorted(averages.keys()):
        est = averages[n]
        err = abs(est - theoretical)
        print(f"{n:>6}  {est:>12.6f}  {err:>12.6f}")


# ============================================================
# Plot
# ============================================================

def plot_results(averages, theoretical):
    """
    Plot Monte Carlo estimates vs N, with theoretical reference line.

    Saves 'monte_carlo_convergence.png' and displays the plot.
    """
    n_list = sorted(averages.keys())
    estimates = [averages[n] for n in n_list]

    fig, ax = plt.subplots(figsize=(12, 7))

    # Monte Carlo estimates — circles connected by lines
    ax.semilogx(n_list, estimates, 'o-',
                color='steelblue', markersize=7, linewidth=1.2,
                label='Monte Carlo Estimate')

    # Theoretical reference line
    label_theory = (r'Theory: $2 - \frac{e}{2}$'
                    f' $\\approx$ {theoretical:.6f}')
    ax.axhline(y=theoretical, color='crimson', linestyle='--',
               linewidth=2, label=label_theory)

    # Labels
    ax.set_xlabel('Number of Trials N', fontsize=12)
    ax.set_ylabel(r'$\mathbb{E}[x_n]$  (Expected Final Number)',
                  fontsize=12)
    ax.set_title(
        'Monte Carlo Estimation of the Expected Final Number\n'
        '(Stop when current draw exceeds previous)',
        fontsize=14)

    ax.legend(fontsize=11, loc='lower right')
    ax.grid(True, which='major', alpha=0.4)
    ax.grid(True, which='minor', alpha=0.15)
    ax.set_xlim(min(n_list) * 0.8, max(n_list) * 1.2)

    fig.tight_layout()
    fig.savefig('monte_carlo_convergence.png', dpi=150)
    print("Plot saved to 'monte_carlo_convergence.png'")
    plt.show()
    plt.close(fig)


# ============================================================
# Main
# ============================================================

def main():
    """Entry point."""
    print("=" * 58)
    print("  Monte Carlo: Expected Final Number x_n")
    print("  Stop when x_n > x_{n-1}  —  Uniform[0, 1]")
    print("=" * 58)
    print()

    averages = run_cumulative_simulation(N_VALUES, seed=RANDOM_SEED)

    print_table(averages, THEORETICAL)
    print()

    save_csv(averages, THEORETICAL)
    print()

    plot_results(averages, THEORETICAL)


if __name__ == '__main__':
    main()
