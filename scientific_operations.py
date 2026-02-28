# scientific_operations.py
# Developer: Rahul
# Feature: Scientific calculator functions

import math

def square_root(a):
    """Calculate the square root of a number."""
    if a < 0:
        raise ValueError("Cannot calculate square root of a negative number!")
    return math.sqrt(a)

def power(base, exponent):
    """Calculate base raised to the power of exponent."""
    return math.pow(base, exponent)

def factorial(n):
    """Calculate the factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers!")
    return math.factorial(int(n))


if __name__ == "__main__":
    print(f"√16 = {square_root(16)}")
    print(f"2^10 = {power(2, 10)}")
    print(f"5! = {factorial(5)}")