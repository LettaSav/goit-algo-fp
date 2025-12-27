import timeit
import matplotlib.pyplot as plt
import numpy as np
from rich.console import Console
from rich.table import Table
from rich import box


# Greedy Algorithm
def greedy_algorithm(items: dict, budget: int) -> list:
    if budget <= 0 or not items:
        return []
    
    item_list = []
    for name, data in items.items():
        efficiency = data["calories"] / data["cost"]
        item_list.append((name, data["cost"], data["calories"], efficiency))
    
    item_list.sort(key=lambda x: x[3], reverse=True)
    
    chosen = []
    remaining = budget
    for name, cost, calories, _ in item_list:
        if cost <= remaining:
            chosen.append(name)
            remaining -= cost
    return chosen



# Dynamic Programming
def dynamic_programming(items: dict, budget: int) -> list:
    if budget <= 0 or not items:
        return []
    
    names = list(items.keys())
    calories = [items[name]["calories"] for name in names]
    costs = [items[name]["cost"] for name in names]
    n = len(names)
    
    K = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(budget + 1):
            if costs[i - 1] <= w:
                K[i][w] = max(
                    K[i - 1][w],
                    calories[i - 1] + K[i - 1][w - costs[i - 1]]
                )
            else:
                K[i][w] = K[i - 1][w]
    
    selected = []
    w = budget
    for i in range(n, 0, -1):
        if K[i][w] != K[i - 1][w]:
            selected.append(names[i - 1])
            w -= costs[i - 1]
    return selected


# Timer Function
def time_function(func, *args, number=1000):
    start = timeit.default_timer()
    for _ in range(number):
        func(*args)
    end = timeit.default_timer()
    return (end - start) / number


# Main Program
if __name__ == "__main__":
    # Food items
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }

    # Budgets to test
    budgets = [100, 500, 1000, 1500]

    # Store results
    results = {"Greedy": [], "Dynamic": []}
    solutions_greedy = []
    solutions_dp = []

    print("Benchmarking: Greedy vs Dynamic Programming\n")

    # Run benchmarks
    for amount in budgets:
        # Get actual solutions
        sol_g = greedy_algorithm(items, amount)
        sol_d = dynamic_programming(items, amount)
        solutions_greedy.append(sol_g)
        solutions_dp.append(sol_d)

        # Time accurately
        t_greedy = time_function(greedy_algorithm, items, amount, number=1000)
        t_dynamic = time_function(dynamic_programming, items, amount, number=1000)
        
        results["Greedy"].append(t_greedy)
        results["Dynamic"].append(t_dynamic)
        

    # Ensure all lists have same length
    n = len(budgets)
    assert len(solutions_greedy) == n, f"Greedy solutions: expected {n}, got {len(solutions_greedy)}"
    assert len(solutions_dp) == n, f"DP solutions: expected {n}, got {len(solutions_dp)}"
    assert len(results["Greedy"]) == n, "Greedy timing length mismatch"
    assert len(results["Dynamic"]) == n, "DP timing length mismatch"


    # Plot Execution Time
    x = np.arange(n)
    width = 0.35

    fig, ax = plt.subplots(figsize=(11, 6))
    bars1 = ax.bar(x - width/2, results["Greedy"], width, label='Greedy', color='#4CAF50')
    bars2 = ax.bar(x + width/2, results["Dynamic"], width, label='Dynamic Programming', color='#2196F3')

    ax.set_xlabel('Budget Amount')
    ax.set_ylabel('Execution Time (seconds)')
    ax.set_title('Greedy vs Dynamic Programming: Execution Time by Budget')
    ax.set_xticks(x)
    ax.set_xticklabels(budgets)
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.7)

    # Add labels on bars
    def add_labels(bars):
        for bar in bars:
            height = bar.get_height()
            if height > 0:
                ax.annotate(f'{height:.6f}s',
                            xy=(bar.get_x() + bar.get_width() / 2, height),
                            xytext=(0, 3),
                            textcoords="offset points",
                            ha='center', va='bottom', fontsize=9)

    add_labels(bars1)
    add_labels(bars2)
    fig.tight_layout()
    plt.show()


    # Rich Table Summary
    console = Console()
    print("\n[bold cyan]=== Algorithm Comparison Summary ===[/bold cyan]")

    table = Table(
        title="Greedy vs Dynamic Programming: Performance & Nutrition",
        box=box.ROUNDED,
        title_style="bold magenta",
        header_style="bold white on blue",
        show_lines=True
    )

    table.add_column("Budget", justify="right", style="bold green")
    table.add_column("Algorithm", justify="center")
    table.add_column("Calories", justify="right", style="yellow")
    table.add_column("Cost", justify="right", style="blue")
    table.add_column("Chosen Items", style="dim")
    table.add_column("Time (s)", justify="right", style="red")
    table.add_column("Status", justify="center")

    for i, budget_val in enumerate(budgets):
        g_items = solutions_greedy[i]
        d_items = solutions_dp[i]

        g_cal = sum(items[name]["calories"] for name in g_items)
        g_cost = sum(items[name]["cost"] for name in g_items)
        d_cal = sum(items[name]["calories"] for name in d_items)
        d_cost = sum(items[name]["cost"] for name in d_items)

        g_time = results["Greedy"][i]
        d_time = results["Dynamic"][i]

        greedy_optimal = (g_cal == d_cal)
        status_g = "[green]✓ Optimal[/green]" if greedy_optimal else "[yellow]⚠ Suboptimal[/yellow]"

        table.add_row(
            str(budget_val),
            "Greedy",
            str(g_cal),
            str(g_cost),
            ", ".join(g_items) if g_items else "–",
            f"{g_time:.6f}",
            status_g
        )
        table.add_row(
            "",
            "Dynamic",
            str(d_cal),
            str(d_cost),
            ", ".join(d_items) if d_items else "–",
            f"{d_time:.6f}",
            "[green]✓ Optimal[/green]"
        )

        if i < n - 1:
            table.add_section()

    console.print(table)

    # Final insight
    speedups = []
    for i in range(n):
        if results["Greedy"][i] > 0:
            speedups.append(results["Dynamic"][i] / results["Greedy"][i])
    
    if speedups:
        avg_speedup = sum(speedups) / len(speedups)
        console.print(f"\n[bold]💡 On average, Greedy is [cyan]{avg_speedup:.1f}x[/cyan] faster than DP.[/bold]")
    else:
        console.print("\n[bold]⚠️  Could not compute speedup (zero greedy time).[/bold]")