# Kevin Bell
# Homework 10 - Program - Sequences and Summations: Find a specific 
# Fibonacci number and verify a summation formula
# CS 2130
# Dr. Mark Huson
# File: cs2130kevinBellHomework10.py
# This program computes the nth Fibonacci number using a recursive algorithm.
# It also computes the summation of all integers up to a given value using a loop,
# and compares the result to the formula n*(n+1)/2.

def fibo(n):
    """
    Computes the nth Fibonacci number using a recursive algorithm.
    
    Args:
    n (int): The position in the Fibonacci sequence.
    
    Returns:
    int: The nth Fibonacci number.
    """
    if n < 2:
        return n
    else:
        return fibo(n-1) + fibo(n-2)

def sum_of_integers_loop(n):
    """
    Computes the sum of all integers from 1 to n using a loop.
    
    Args:
    n (int): The upper bound of the summation.
    
    Returns:
    int: The sum of all integers from 1 to n.
    """
    total = 0
    for i in range(1, n+1):
        total += i
    return total

def sum_of_integers_formula(n):
    """
    Computes the sum of all integers from 1 to n using the formula n*(n+1)/2.
    
    Args:
    n (int): The upper bound of the summation.
    
    Returns:
    int: The sum of all integers from 1 to n.
    """
    return n * (n + 1) // 2

# Main program
if __name__ == "__main__":
    # Read the first integer to compute the Fibonacci number
    n1 = int(input("Enter an integer for the Fibonacci computation: "))
    # Compute and display the nth Fibonacci number
    fib_number = fibo(n1)
    print(f"The {n1}th Fibonacci number is: {fib_number}")
    
    # Read the second integer to compute the summation
    n2 = int(input("Enter an integer for the summation computation: "))
    # Compute the summation using a loop
    sum_loop = sum_of_integers_loop(n2)
    # Compute the summation using the formula
    sum_formula = sum_of_integers_formula(n2)
    
    # Display the results
    print(f"The sum of all integers from 1 to {n2} using a loop is: {sum_loop}")
    print(f"The sum of all integers from 1 to {n2} using the formula is: {sum_formula}")
    
    # Compare the results
    if sum_loop == sum_formula:
        print("The results from the loop and the formula are the same.")
    else:
        print("The results from the loop and the formula are different.")