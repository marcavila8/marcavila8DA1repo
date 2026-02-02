# main.py
# Marc Avila
# 1/29/26
"""
Main program that completes:
Task 1: Display list and sort in descending order
Task 2: Compute and display statistics
Task 3: Replace values in a user-defined range with 0
Bonus: Print list in reverse using a custom loop
"""

# Declare the list of floating point numbers
points_per_game = [
    12.8, 2.3, 2.5, 10.6, 0.0,
    11.8, 11.3, 5.8, 4.7,
    10.8, 17.3, 0.0, 5.9
]

# --------------------
# Task 1: Sort list
# --------------------
print("Original list:")
print(points_per_game)

sorted_points = points_per_game.copy()
sorted_points.sort(reverse=True)

print("\nList sorted in descending order:")
print(sorted_points)

# --------------------
# Task 2: Statistics
# --------------------
count = len(points_per_game)
total = sum(points_per_game)
average = total / count

sorted_for_median = sorted(points_per_game)
median = sorted_for_median[count // 2]

smallest = min(points_per_game)
largest = max(points_per_game)

print("\nStatistics Summary")
print("------------------")
print(f"Count: {count}")
print(f"Average (mean): {average:.2f}")
print(f"Median: {median}")
print(f"Smallest value: {smallest}")
print(f"Largest value: {largest}")

# --------------------
# Task 3: Replace range
# --------------------
start = float(input("\nEnter starting value: "))
end = float(input("Enter ending value: "))

for i in range(len(points_per_game)):
    if start <= points_per_game[i] <= end:
        points_per_game[i] = 0.0

print("\nModified list:")
print(points_per_game)

# --------------------
# Bonus Task
# --------------------
def print_reverse_bonus(alist):
    for i in range(len(alist) - 1, -1, -1):
        print(alist[i], end="")
        if i != 0:
            print(" ~ ", end="")
    print()

print("\nBonus: List printed in reverse")
print_reverse_bonus(points_per_game)
