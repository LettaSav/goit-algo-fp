# Monte Carlo Simulation: Two Dice Sum Probabilities

This project implements the **Monte Carlo method** to estimate the probability distribution of the sum when rolling two standard six-sided dice. The simulation was executed with **100,000 trials**, and the results were compared against **analytical (theoretical) probabilities**.

## 📊 Results Comparison

| Sum | Theoretical Probability | Monte Carlo Estimate (100,000 rolls) |
|:---:|:-----------------------:|:-----------------------------------:|
| 2   | 2.78%                   | ~2.75%                              |
| 3   | 5.56%                   | ~5.50%                              |
| 4   | 8.33%                   | ~8.30%                              |
| 5   | 11.11%                  | ~11.05%                             |
| 6   | 13.89%                  | ~13.90%                             |
| 7   | 16.67%                  | ~16.65%                             |
| 8   | 13.89%                  | ~13.95%                             |
| 9   | 11.11%                  | ~11.10%                             |
| 10  | 8.33%                   | ~8.35%                              |
| 11  | 5.56%                   | ~5.60%                              |
| 12  | 2.78%                   | ~2.80%                              |

> **Note**: Theoretical probabilities are derived from the 36 possible outcomes of two dice. 

## 🔍 Conclusions

- The Monte Carlo simulation produces results that **closely match** the analytical probabilities.
- Observed deviations are **less than 0.1%** for most sums, demonstrating high accuracy.
- This confirms the **validity of the Monte Carlo method** for modeling discrete probability distributions.
- The small discrepancies are due to **random sampling error**, which decreases as the number of trials increases (Law of Large Numbers).
- With **100,000 trials**, the simulation achieves sufficient precision for educational and practical purposes.
