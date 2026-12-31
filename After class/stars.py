# ============================================
# Star Pyramid Section
# ============================================
print("=== Star Pyramid Generator ===")
rows = int(input("Enter the number of rows: "))

print("\n--- Star Pyramid ---")
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()


# ============================================
# Floyd's Triangle
# ============================================
print("\n=== Floyd's Triangle ===")
rows = int(input("Enter the number of rows: "))

print("--- Floyd's Triangle ---")
number = 1
for i in range(1, rows + 1):
    for j in range(i):
        print(number, end=" ")
        number += 1
    print()


# ============================================
# Diamond Pattern
# ============================================
print("\n=== Diamond Pattern ===")
diamond_rows = int(input("Enter the diamond row size: "))

if diamond_rows % 2 == 0:
    half_rows = diamond_rows // 2
else:
    half_rows = diamond_rows // 2 + 1

print("--- Diamond Pattern ---")

for i in range(1, half_rows + 1):
    for spaces in range(half_rows - i):
        print(" ", end="")
    for j in range(1, i + 1):
        print(j, end="")
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()

for i in range(half_rows - 1, 0, -1):
    for spaces in range(half_rows - i):
        print(" ", end="")
    for j in range(1, i + 1):
        print(j, end="")
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()