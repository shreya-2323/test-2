import unittest
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b



    print("Student Calculator Application")
    print("Addition:", add(20, 20))
    print("Subtraction:", subtract(30, 10))
    print("Multiplication:", multiply(5, 4))

    print("\nExecuting Automated Tests...\n", flush=True)
    unittest.main(argv=['first-arg-is-ignored'])
