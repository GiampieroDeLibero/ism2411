# Lab 10 - Inventory List Manager
# Giampiero De Libero - ISM2411, Fall 2026
#
# Reflection
#
# 1. What surprised me most about lists:
#    I expected a list to work like a column in Excel, where copying it gives
#    you a separate copy. In Python, methods like .append(), .remove() and
#    .sort() change the original list in place and return None, so writing
#    inventory = inventory.sort() actually throws the list away.
#
# 2. A business situation where a list would have saved time:
#    Tracking daily sales for a small store means typing numbers into a sheet
#    and rebuilding SUM, AVERAGE and filter formulas every time the range
#    changes. With a Python list I can append each day's number and get the
#    total, average and the days above a target in a few lines that work no
#    matter how many days there are.


# Exercise 1: Build the list
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))

# Exercise 2: Index practice
print(inventory[0])                      # first item
print(inventory[-1])                     # last item
print(inventory[len(inventory) // 2])    # middle item

# Exercise 3: Slicing
print(inventory[:3])     # first three
print(inventory[-2:])    # last two
print(inventory[::2])    # every other item

# Exercise 4: Modify
inventory.append("envelope")
print(inventory)
inventory.remove("tape")
print(inventory)
inventory.sort()
print(inventory)

# Exercise 5: Tuple comparison
coords = (40.7128, -74.0060)  # New York City
try:
    coords[0] = 99
except TypeError:
    print("TypeError: tuples can't be changed. That's why they fit coordinates:"
          " a location's latitude and longitude should never be edited by accident.")
print(coords)

# Exercise 6: Sales statistics
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
average = total / count
print(f"Total: {total} | Count: {count} | Average: {average} | "
      f"Best: {max(sales)} | Worst: {min(sales)}")

# Exercise 7: Accumulator pattern
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.9, 2))
print("Original:  ", prices)
print("Discounted:", discounted)

# Exercise 8: Filter above threshold
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for amount in sales:
    if amount > 300:
        high_sales.append(amount)
print(high_sales)
print(f"Count: {len(high_sales)}")
print(f"Avg: {sum(high_sales) / len(high_sales):.2f}")
