"""
Day 24: Python for Statistical Analysis and NumPy
30 Days of Python Course
"""

import matplotlib.pyplot as plt
import numpy as np

# 1. CREATING ARRAYS & DATA TYPES

print("=== 1. CREATING ARRAYS & CONVERSIONS ===")

# Creating 1D and 2D arrays from lists
python_list = [1, 2, 3, 4, 5]
numpy_int_arr = np.array(python_list)
numpy_float_arr = np.array(python_list, dtype=float)

two_dim_list = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
numpy_2d_arr = np.array(two_dim_list)

print("1D Array:", numpy_int_arr, "| Shape:", numpy_int_arr.shape)
print("Float Array:", numpy_float_arr, "| Dtype:", numpy_float_arr.dtype)
print("2D Array:\n", numpy_2d_arr, "\nShape:", numpy_2d_arr.shape)

# Type conversion
bool_arr = np.array([0, 1, -1, 0], dtype=bool)
print("Boolean Array:", bool_arr)

# Array back to Python List
list_converted = numpy_2d_arr.tolist()
print("Converted back to list:", list_converted)


# 2. VECTORIZED MATHEMATICAL OPERATIONS

print("\n=== 2. MATHEMATICAL OPERATIONS ===")

arr = np.array([1, 2, 3, 4, 5])
print("Original:", arr)
print("Addition (+10):", arr + 10)
print("Subtraction (-10):", arr - 10)
print("Multiplication (*10):", arr * 10)
print("Division (/10):", arr / 10)
print("Modulus (%3):", arr % 3)
print("Exponentiation (**2):", arr ** 2)


# 3. SLICING & RESHAPING

print("\n=== 3. SLICING, RESHAPING & STACKING ===")

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("First Row:", matrix[0])
print("Second Column:", matrix[:, 1])
print("2x2 Sub-matrix:\n", matrix[0:2, 0:2])
print("Reversed Matrix:\n", matrix[::-1, ::-1])

# Reshaping and flattening
flat_arr = matrix.flatten()
print("Flattened:", flat_arr)
reshaped = flat_arr.reshape(3, 3)
print("Reshaped back to 3x3:\n", reshaped)

# Stacking
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("Horizontal Stack:", np.hstack((a, b)))
print("Vertical Stack:\n", np.vstack((a, b)))

# 4. SEQUENCES & RANDOM NUMBER GENERATION

print("\n=== 4. SEQUENCES & RANDOM NUMBERS ===")

even_numbers = np.arange(2, 20, 2)
spaced_lines = np.linspace(1.0, 5.0, num=5)
print("Arange (Evens):", even_numbers)
print("Linspace:", spaced_lines)

# Random generation
np.random.seed(42)  # Set seed for reproducibility
random_floats = np.random.random(3)
random_ints = np.random.randint(0, 10, size=(2, 3))
print("Random Floats:", random_floats)
print("Random Ints Matrix (2x3):\n", random_ints)

# 5. STATISTICAL FUNCTIONS & LINEAR ALGEBRA

print("\n=== 5. STATISTICS & LINEAR ALGEBRA ===")

data = np.random.normal(loc=50, scale=10, size=1000)

print(f"Min: {np.min(data):.2f}")
print(f"Max: {np.max(data):.2f}")
print(f"Mean: {np.mean(data):.2f}")
print(f"Median: {np.median(data):.2f}")
print(f"Standard Deviation: {np.std(data):.2f}")
print(f"Variance: {np.var(data):.2f}")

# Linear algebra operations
f = np.array([1, 2, 3])
g = np.array([4, 5, 6])
dot_product = np.dot(f, g)
print("\nDot Product:", dot_product)

mat_a = np.array([[1, 2], [3, 4]])
mat_b = np.array([[5, 6], [7, 8]])
mat_mult = np.matmul(mat_a, mat_b)
determinant = np.linalg.det(mat_a)

print("Matrix Multiplication:\n", mat_mult)
print("Determinant of A:", round(determinant, 4))


# 6. PLOTTING DEMONSTRATION

def plot_normal_distribution():
    """Generates and plots a Gaussian Normal Distribution."""
    mu, sigma, samples = 28, 15, 10000
    x = np.random.normal(mu, sigma, samples)
    
    plt.figure(figsize=(8, 4))
    plt.hist(x, bins=50, color='skyblue', edgecolor='black', alpha=0.7)
    plt.title('Gaussian Normal Distribution ($\mu=28, \sigma=15$)')
    plt.xlabel('Values')
    plt.ylabel('Frequency')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    print("\nExecuting Day 24 examples successfully.")
    # Uncomment the following line if you wish to render the distribution plot:
    # plot_normal_distribution()