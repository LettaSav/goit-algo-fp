import random
from rich.console import Console
from rich.table import Table
from rich import box

# Function to simulate rolling two cubes and calculating sum probabilities
def cubes_number_chance():
    cubes=2
    num_samples = 100000
    counts = [0] * 13  # Possible sums range from 2 to 12
    for _ in range(num_samples):
        random_numbers = [random.randint(1, 6) for _ in range(cubes)]
        sum_value = sum(random_numbers)
        counts[sum_value] += 1

    probability = {}
    # Calculate probabilities
    for sum_value in range(2, 13):
        probability[sum_value] = counts[sum_value] / num_samples

    return probability, counts , num_samples

probabilities, counts, num_samples = cubes_number_chance()
print(probabilities)

# Theoretical probabilities (based on 36 outcomes)
theoretical_counts = {2:1, 3:2, 4:3, 5:4, 6:5, 7:6, 8:5, 9:4, 10:3, 11:2, 12:1}
theoretical_prob = {s: cnt / 36 for s, cnt in theoretical_counts.items()}

# Rich Table Summary
console = Console()

table = Table(
    title="Cube Probability Summary",
    box=box.ROUNDED,
    title_style="bold magenta",
    header_style="bold white on blue",
    show_lines=True
    )

#Add columns
table.add_column("Sum", justify="right", style="bold green")
table.add_column("Probability (Count / Total)", justify="center")
table.add_column("Theoretical", justify="center")

for sum_value in range(2, 13):
    pct_str = f"{probabilities[sum_value]:.2%}" # Convert to percentage  
    counter = counts[sum_value] # Number of occurrences
    result = f'{pct_str} ({counter}/{num_samples})' # Format string
    theoretical = f"{theoretical_prob[sum_value]:.2%}"
    table.add_row(str(sum_value), result, theoretical)

console.print(table)

