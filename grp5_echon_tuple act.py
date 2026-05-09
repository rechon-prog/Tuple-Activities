# Tuple Activities
# (Ordered, immutable, indexed)

print("Echon, Rian Anthony P.")
print("BSIT-1V")

# 🔹 Activity 1: Access Elements
colors = ("red", "green", "blue")

# Print the first and last item
print("\nActivity 1")
print("First item:", colors[0])
print("Last item:", colors[-1])


# 🔹 Activity 2: Slicing
numbers = (10, 20, 30, 40, 50)

# Print (20, 30, 40)
print("\nActivity 2")
print("Sliced tuple:", numbers[1:4])


# 🔹 Activity 3: Tuple Methods
nums = (1, 2, 2, 3, 2)

# Count how many times 2 appears
count_2 = nums.count(2)

# Find index of 3
index_3 = nums.index(3)

print("\nActivity 3")
print("Count of 2:", count_2)
print("Index of 3:", index_3)


# 🔹 Activity 4: Tuple Packing & Unpacking
point = (5, 10)

# Assign values to x and y
x, y = point

# Print values
print("\nActivity 4")
print("x =", x)
print("y =", y)


# 🔹 Activity 5: Combine Tuples
t1 = (1, 2)
t2 = (3, 4)

# Combine and repeat twice
combined = (t1 + t2) * 2

print("\nActivity 5")
print("Combined tuple:", combined)
