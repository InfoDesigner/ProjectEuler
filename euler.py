import math
from collections.abc import Iterator


def fib_generator(n:int, type="sequence_length") -> Iterator[int]:
    """Generates Fibonacci numbers

    Args:
        n (int): sequence limiter

        type: 
            if type = sequence_length, sequence will include n numbers.
                fib_generator(10, type="sequence_length") = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]

            if type = number_cap, sequence will only inlude numbers less than n.
                fib_generator(10, type="number_cap") = [1, 1, 2, 3, 5, 8]

    """

    x, y = 1, 1
    count = 0

    if type == "number_cap" :
        while x < n:
            yield x
            x, y = y, x + y

    elif type == "sequence_length":
        while count < n:
            yield x
            x, y = y, x + y
            count += 1

def find_divisors(n:int) -> list[int]:
    """
        Finds the divisors for a given integer n.

        print(find_divisors(20)) # [1, 2, 4, 5, 10]

    """
    divisors = []
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            if i * i == n:  # If i is the square root, it's counted once
                divisors.append(i)
            else:  # Otherwise, i and n/i are distinct factors
                divisors.extend([i, int(n/i)])
    return sorted(divisors)[:-1]

def least_common_multiple(a:int, b:int) -> int:
    """
        Calculates the Least Common Multiple of two numbers.

        print(least_common_multiple(5, 10)) # 10
    """
    # Using the formula: lcm(a, b) = |a*b| // gcd(a, b)

    return abs(a * b) // math.gcd(a, b)

def is_prime(number:int) -> bool:
    """
        Tests whether a number is prime
    """    

    if number <= 1:
        return False  # Numbers less than or equal to 1 are not prime
    if number == 2:
        return True   # 2 is the only even prime number
    if number % 2 == 0:
        return False  # Other even numbers are not prime

    # Check for divisibility by odd numbers up to the square root of the number
    for i in range(3, int(math.sqrt(number)) + 1, 2):
        if number % i == 0:
            return False
    return True

def find_next_prime(x:int) -> int:
    """ 
        Finds the next highest prime number
        find_next_prime(3) = 5
    """    
    while True:
        x = x + 2
        if is_prime(x):
            return (x)

def generate_n_prime_numbers(length_primes:int) -> list[int]:
    """
        Returns prime_numbers up to length n

        generate_n_prime_numbers(10)) # [1, 2, 3, 5, 7, 11, 13, 17, 19, 23]

        """

    primes = [1, 2, 3]

    while len(primes) < length_primes:
        x = primes[-1]
        primes.append(find_next_prime(x))

    return primes
