import marimo

__generated_with = "0.19.11"
app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""
    ## <span style="color: #c211ee;">Common Functions</span>
    """)
    return


@app.cell
def _():
    from math import prod, sqrt, factorial, gcd, isqrt
    from functools import cache
    from collections.abc import Iterator
    from collections import deque
    from itertools import permutations, combinations
    from rich.pretty import pprint as pp
    from fractions import Fraction
    from pathlib import Path
    from sympy import primerange, isprime, prime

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
        for i in range(1, int(sqrt(n)) + 1):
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

        return abs(a * b) // gcd(a, b)

    return (
        Fraction,
        Path,
        combinations,
        deque,
        factorial,
        isprime,
        isqrt,
        permutations,
        pp,
        prime,
        primerange,
        prod,
        sqrt,
    )


@app.cell
def _(mo):
    mo.md(r"""
    ## <span style="color: #51e915;">Completed</span>
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [26 | Reciprocal Cycles](https:///projecteuler.net/problem=26)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    A unit fraction contains $1$ in the numerator. The decimal representation of the unit fractions with denominators $2$ to $10$ are given:

    1/2 = 0.5<br>
    1/3 = 0.(3)<br>
    1/4 = 0.25<br>
    1/5 = 0.2<br>
    1/6 = 0.1(6)<br>
    1/7 = 0.(142857)<br>
    1/8 = 0.125<br>
    1/9 = 0.(1)<br>
    1/10 = 0.1<br>

    Where $0.1(6)$ means $0.166666$ $\cdots$, and has a $1$-digit recurring cycle. It can be seen that $1/7$ has a $6$-digit recurring cycle.

    Find the value of $d \lt 1000$ for which $1/d$ contains the longest recurring cycle in its decimal fraction part.
    """)
    return


@app.cell
def _():
    def find_cycle_length(d: int) -> int:
        """
        Calculates the length of the recurring cycle for 1/d.
        """
        # remainders stores the remainders seen so far and their positions
        remainders = {}
        remainder = 1
        position = 0

        while remainder not in remainders:
            # If remainder becomes 0, the decimal terminates, cycle length is 0
            if remainder == 0:
                return 0

            # Store the current remainder and its position
            remainders[remainder] = position

            # Simulate long division: multiply remainder by 10 and take modulo d
            remainder = (remainder * 10) % d
            position += 1

        # The cycle length is the difference in positions
        return position - remainders[remainder]

    def reciprocal_cycles() -> dict[str, int]:
        """
        Finds the value < 1000 with the longest recurring cycle.
        """
        max_length = 0
        max_length_value = 0

        # Check all denominators from 2 to 999
        for value in range(2, 1000):
            length = find_cycle_length(value)
            if length > max_length:
                max_length = length
                max_length_value = value

        return {"max_length_value": max_length_value,
                "max_length": max_length}

    print(reciprocal_cycles())
    return


@app.cell
def _(mo):
    mo.md("""
    #### [27 | Quadratic Primes](https:///projecteuler.net/problem=27)
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    Euler discovered the remarkable quadratic formula:
    $n^2 + n + 41$

    It turns out that the formula will produce $40$ primes for the consecutive integer values $0 \le n \le 39$.

    However, when $n = 40, 40^2 + 40 + 41 = 40(40 + 1) + 41$ is divisible by $41$, and certainly when $n = 41, 41^2 + 41 + 41$ is clearly divisible by $41$.

    The incredible formula $n^2 - 79n + 1601$ was discovered, which produces $80$ primes for the consecutive values $0 \le n \le 79$.

    The product of the coefficients, $-79$ and $1601$, is $-126479$.

    Considering quadratics of the form:

    $n^2 + an + b$, where $|a| 1000$ and $|b| \le 1000$ where $|n|$ is the modulus/absolute value of $n$ e.g. $|11| = 11$ and $|-4| = 4$

    Find the product of the coefficients, $a$ and $b$, for the quadratic expression that produces the maximum number of primes for consecutive values of $n$, starting with $n = 0$.
    """)
    return


@app.cell
def _(primerange):
    twenty_seven_primes = set(primerange(1000000))

    def num_primes(x:int, y:int) -> int:
        n = 0
        while n**2 + (x * n) + y in twenty_seven_primes:
            n += 1
        return n - 1

    def gen_max_primes(limit: int) -> int:


        max_primes = 0
        ans = (0, 0)

        for x in range(-limit, limit):
            for y in range(-limit, limit):
                if x % 2 and y in twenty_seven_primes:
                    tst = num_primes(x, y)
                    if tst > max_primes:
                        ans, max_primes = (x, y), tst

        print({ans: max_primes})
        return ans[0] * ans[1]

    print(gen_max_primes(1000))
    return


@app.cell
def _(mo):
    mo.md("""
    #### [28 | Number Spiral Diagonals](https:///projecteuler.net/problem=28)
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    Starting with the number $1$ and moving to the right in a clockwise direction a $5$ by $5$ spiral is formed as follows:

        21 22 23 24 25
        20  7  8  9 10
        19  1  2  3 11
        18  6  5  4 12
        17 16 15 14 13

    It can be verified that the sum of the numbers on the diagonals is $101$.

    What is the sum of the numbers on the diagonals in a $1001$ by $1001$ spiral formed in the same way?
    """)
    return


@app.cell
def _():
    def grid_diag(x: int) -> int:
        total_sum = 1  # Start with the center '1'
        current_num = 1
        # Iterate through the size of the layers (3x3, 5x5, ..., 1001x1001)
        for layer_size in range(3, x + 2, 2):
            # The step for each corner in the current layer
            step = layer_size - 1
            # Calculate the four corners of the current layer
            for _ in range(4):
                current_num += step
                total_sum += current_num
        return total_sum

    print(grid_diag(1001)) # Output: 669171001
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [29 | Distinct Powers](https:///projecteuler.net/problem=29)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Consider all integer combinations of $a^b$ for $2 \le a \le 5$ and $2 \le b \le 5$:
    $$\begin{array}{rrrr}
    2^2=4, 2^3=8, 2^4=16, 2^5=32\\
    3^2=9, 3^3=27, 3^4=81, 3^5=243\\
    4^2=16, 4^3=64, 4^4=256, 4^5=1024\\
    5^2=25, 5^3=125, 5^4=625, 5^5=3125
    \end{array}$$
    If they are then placed in numerical order, with any repeats removed, we get the following sequence of $15$ distinct terms:
    $$4, 8, 9, 16, 25, 27, 32, 64, 81, 125, 243, 256, 625, 1024, 3125.$$
    How many distinct terms are in the sequence generated by $a^b$ for $2 \le a \le 100$ and $2 \le b \le 100$?
    """)
    return


@app.cell
def _():
    print(len({a**b for a in range(2, 101) for b in range(2, 101)}))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [30 | Digit Fifth Powers](https:///projecteuler.net/problem=30)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Surprisingly there are only three numbers that can be written as the sum of fourth powers of their digits:
    $$\begin{align}
    1634 = 1^4 + 6^4 + 3^4 + 4^4\\
    8208 = 8^4 + 2^4 + 0^4 + 8^4\\
    9474 = 9^4 + 4^4 + 7^4 + 4^4
    \end{align}$$
    As $1 = 1^4$ is not a sum it is not included.
    The sum of these numbers is $1634 + 8208 + 9474 = 19316$.
    Find the sum of all the numbers that can be written as the sum of fifth powers of their digits.
    """)
    return


@app.cell
def _():
    thirty = []

    for i in range(2, 999999):
        if sum([int(x)**5 for x in str(i)]) == i:
            thirty.append(i)

    print(thirty)
    print(sum(thirty))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [31 | Coin Sums](https:///projecteuler.net/problem=31)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    <p>In the United Kingdom the currency is made up of pound (£) and pence (p). There are eight coins in general circulation:</p>
    <blockquote>1p, 2p, 5p, 10p, 20p, 50p, £1 (100p), and £2 (200p).</blockquote>
    <p>It is possible to make £2 in the following way:</p>
    <blockquote>1×£1 + 1×50p + 2×20p + 1×5p + 1×2p + 3×1p</blockquote>
    <p>How many different ways can £2 be made using any number of coins?</p>
    """)
    return


@app.cell
def _():
    coins = [1, 2, 5, 10, 20, 50, 100, 200]
    coins_target = 200

    def count_ways_dp(coins: list[int], target: int, all=False):
        """
        Count ways to make target using coins.
        Uses dynamic programming - O(n * target) time, O(target) space
        """
        # dp[i] = number of ways to make sum i
        dp = [0] * (target + 1)
        dp[0] = 1  # One way to make 0 (use no coins)

        for coin in coins:
            # For each coin, update all sums >= coin
            for amount in range(coin, target + 1):
                dp[amount] += dp[amount - coin]

        if all:
            return dp
        else:
            return dp[target]


    print(count_ways_dp(coins, coins_target))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [32 | Pandigital Products](https:///projecteuler.net/problem=32)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    We shall say that an $n$-digit number is pandigital if it makes use of all the digits $1$ to $n$ exactly once; for example, the $5$-digit number, $15234$, is $1$ through $5$ pandigital.

    The product $7254$ is unusual, as the identity, $39 \times 186 = 7254$, containing multiplicand, multiplier, and product is $1$ through $9$ pandigital.

    Find the sum of all products whose multiplicand/multiplier/product identity can be written as a $1$ through $9$ pandigital.

    HINT: Some products can be obtained in more than one way so be sure to only include it once in your sum.
    """)
    return


@app.cell
def _(permutations, pp):
    thirty_two_cap = 10
    thirty_two_data = list(range(1, thirty_two_cap))
    pandigital_products = []

    # Generate the permutations, then limit to 5 to get 4 digit products from 2/3 digit factors

    perms_iterator = permutations(thirty_two_data, len(thirty_two_data))
    all_permutations = list(perms_iterator)
    all_permutations_short_list = list(set([p[:5] for p in all_permutations]))


    def pandigital_test(num_set):

        x1 = int("".join([str(x) for x in num_set[:2]]))
        y1 = int("".join([str(x) for x in num_set[2:5]]))
        x2 = int("".join([str(x) for x in num_set[:1]]))
        y2 = int("".join([str(x) for x in num_set[1:5]]))

        xy_test(x1, y1)
        xy_test(x2, y2)

    def xy_test(x, y):

        valid = set(list(range(1, thirty_two_cap)))
        product = x * y
        combined = str(x) + str(y) + str(product)
        digits = set(int(d) for d in combined)

        # gets rid of sets with duplicates
        if len(digits) != len(combined):
            return
        if digits == valid:
            pandigital_products.append([x, y, product])

    for num_set in all_permutations_short_list:
        pandigital_test(num_set)

    thirty_two_ans_list = set([pp[2] for pp in pandigital_products])

    pp(pandigital_products)
    pp(thirty_two_ans_list)
    pp(sum(thirty_two_ans_list))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [33 | Digit Cancelling Fractions](https:///projecteuler.net/problem=33)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The fraction $49/98$ is a curious fraction, as an inexperienced mathematician in attempting to simplify it may incorrectly believe that $49/98 = 4/8$, which is correct, is obtained by cancelling the $9$s.
    We shall consider fractions like, $30/50 = 3/5$, to be trivial examples.
    There are exactly four non-trivial examples of this type of fraction, less than one in value, and containing two digits in the numerator and denominator.
    If the product of these four fractions is given in its lowest common terms, find the value of the denominator.
    """)
    return


@app.cell
def _(Fraction, combinations, prod):
    def digit_cancelling_fractions():

        limit = 100
        num_set = list(range(10, limit))
        perms = list(combinations(num_set, 2))
        str_nums = [str(num[0]) + str(num[1]) for num in perms]
        cancelling_fractions = []

        for num in str_nums:

            x, y = int(num[0:2]), int(num[-2:])
            frac = x / y

            for i in range(1, 10):
                c = str(i)
                if str(x).count(c) == 1 and str(y).count(c) == 1 and num.count("0") == 0:

                    short_num = num.replace(c, '')
                    test_frac = int(short_num[0]) / int(short_num[1])

                    if test_frac == frac:
                        cancelling_fractions.append(num)

        ans = []

        for cfrac in cancelling_fractions:
            cfracx, cfracy = int(cfrac[0:2]), int(cfrac[-2:])
            ans.append(Fraction(cfracx, cfracy))

        print(1/prod(ans))

        print(cancelling_fractions)

    digit_cancelling_fractions()
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [34 | Digit Factorials](https:///projecteuler.net/problem=34)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    $145$ is a curious number, as $1! + 4! + 5! = 1 + 24 + 120 = 145$.
    Find the sum of all numbers which are equal to the sum of the factorial of their digits.
    Note: As $1! = 1$ and $2! = 2$ are not sums they are not included.
    """)
    return


@app.cell
def _(factorial, pp):
    def gen_digit_factorials() -> list:
        digit_factorials = []

        for x in range(10, 100000):

            if sum(factorial(int(x_char)) for x_char in str(x)) == x:
                digit_factorials.append(x)

        return digit_factorials

    pp(sum(gen_digit_factorials()))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [35 | Circular Primes](https:///projecteuler.net/problem=35)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The number, $197$, is called a circular prime because all rotations of the digits: $197$, $971$, and $719$, are themselves prime.
    There are thirteen such primes below $100$: $2, 3, 5, 7, 11, 13, 17, 31, 37, 71, 73, 79$, and $97$.
    How many circular primes are there below one million?
    """)
    return


@app.cell
def _(deque, prime, primerange):
    def circulate_num(x:int) -> list[int]:
        ret_nums = []
        d = deque(str(x))

        for i in range(len(d)):
            d.rotate(1)
            ret_nums.append(int("".join(d)))


        return sorted(ret_nums)


    def circular_primes(limit:int) -> list:
        start_primes = set(primerange(limit))
        ret_nums = []

        for prime_no in start_primes:
            circular_set = set(num for num in circulate_num(prime_no)) # type: ignore
            if circular_set.issubset(start_primes):
                ret_nums.append(prime)

        return ret_nums

    print(circulate_num(197))
    print(len(circular_primes(100)))
    print(len(circular_primes(1000000)))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [36 | Double-base Palindromes](https:///projecteuler.net/problem=36)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The decimal number, $585 = 1001001001_2$ (binary), is palindromic in both bases.
    Find the sum of all numbers, less than one million, which are palindromic in base $10$ and base $2$.
    (Please note that the palindromic number, in either base, may not include leading zeros.)
    """)
    return


@app.cell
def _():

    def is_palindrome(int_value:int) -> bool:

        str_int = str(int_value)
        bin_int = str(bin(int_value))[2:]
        return str_int == str_int[::-1] and bin_int == bin_int[::-1]



    def double_base_palindrome(limit:int) -> list:
        ret_list = []

        for i in range(1, limit):
            if is_palindrome(i):
                ret_list.append(i)

        return ret_list 

    print(sum(double_base_palindrome(1000000)))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [37 | Truncatable Primes](https:///projecteuler.net/problem=37)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The number $3797$ has an interesting property. Being prime itself, it is possible to continuously remove digits from left to right, and remain prime at each stage: $3797$, $797$, $97$, and $7$. Similarly we can work from right to left: $3797$, $379$, $37$, and $3$.
    Find the sum of the only eleven primes that are both truncatable from left to right and right to left.
    NOTE: $2$, $3$, $5$, and $7$ are not considered to be truncatable primes.
    """)
    return


@app.cell
def _(isprime, prime, primerange):
    def is_truncatable(int_value:int) -> bool:
        """Checks if a number is both left and right truncatable prime."""

        str_prime = str(int_value)

        for i in range(1, len(str_prime)):

            if not isprime(int(str_prime[:-i])):
                return False
            if not isprime(int(str_prime[i:])):
                return False

        return True

    def truncatable_primes(limit:int) -> list:

        primes = list(primerange(int(prime(limit)) + 1))
        truncatable_primes = [prime_no for prime_no in primes if is_truncatable(prime_no) and prime_no > 10] #type: ignore

        return truncatable_primes


    print(truncatable_primes(100000))
    print(sum(truncatable_primes(100000)))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [38 | Pandigital Multiples](https:///projecteuler.net/problem=38)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Take the number $192$ and multiply it by each of $1$, $2$, and $3$:
    $$\begin{align}
    192 \times 1 = 192\\
    192 \times 2 = 384\\
    192 \times 3 = 576
    \end{align}$$
    By concatenating each product we get the $1$ to $9$ pandigital, $192384576$. We will call $192384576$ the concatenated product of $192$ and $(1,2,3)$.
    The same can be achieved by starting with $9$ and multiplying by $1$, $2$, $3$, $4$, and $5$, giving the pandigital, $918273645$, which is the concatenated product of $9$ and $(1,2,3,4,5)$.
    What is the largest $1$ to $9$ pandigital $9$-digit number that can be formed as the concatenated product of an integer with $(1,2, \dots, n)$ where $n \gt 1$?
    """)
    return


@app.cell
def _(pp):
    def concatenated_product(n:int, y:int) -> dict:
        cp = ''

        for i in range(1, y + 1):
            cp += str(n * i)

        return {"n": n,
                "y": y,
                "pandigital": sorted(list(cp)) == sorted(list(map(str, range(1, 10)))),
                "concatenated_product": int(cp)}

    def pandigital_multiples():
        ret_list = []
        for n in range(1, 10000):
            for y in range(1, 7):
                cp_dict = concatenated_product(n, y)
                if cp_dict["pandigital"]:
                    ret_list.append(cp_dict)


        return sorted(ret_list, key=lambda cp: cp['concatenated_product'], reverse=True)


    pp(pandigital_multiples()[0]["concatenated_product"])
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [39 | Integer Right Triangles](https:///projecteuler.net/problem=39)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    If $p$ is the perimeter of a right angle triangle with integral length sides, $\{a, b, c\}$, there are exactly three solutions for $p = 120$.
    $\{20,48,52\}$, $\{24,45,51\}$, $\{30,40,50\}$
    For which value of $p \le 1000$, is the number of solutions maximised?
    """)
    return


@app.cell
def _(pp):
    def find_special_pythagorean_triplet(target_sum=120) -> list[dict[str, int]]:
        """
        Finds the unique Pythagorean triplet (a, b, c) such that a < b < c,
        a^2 + b^2 = c^2, and a + b + c = target_sum.
        Returns the product a * b * c.
        """
        ans = []

        for a in range(1, target_sum // 3):
            for b in range(a + 1, target_sum // 2):
                c = target_sum - a - b
                if a**2 + b**2 == c**2:
                    ans.append({"target_sum": target_sum,
                                "a": a,
                                "b": b,
                                "c": c,
                                })
        return ans

    def integer_right_triangles(cap=1000):
        answers = []
        highest = 0

        for i in range(cap + 1):
            i_triplets = find_special_pythagorean_triplet(i)
            if len(i_triplets) > highest:
                highest = len(i_triplets)
                answers.append(i_triplets)

        return sorted(answers, key=len, reverse=True)


    pp(integer_right_triangles()[0][0]["target_sum"])
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [40 | Champernowne's Constant](https:///projecteuler.net/problem=40)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    An irrational decimal fraction is created by concatenating the positive integers:

    $$0.12345678910{\color{red}\mathbf 1}112131415161718192021\cdots$$

    It can be seen that the $12th$ digit of the fractional part is $1$.

    If $d_n$ represents the $nth$ digit of the fractional part, find the value of the following expression.

    $$d_1 \times d_{10} \times d_{100} \times d_{1000} \times d_{10000} \times d_{100000} \times d_{1000000}$$
    """)
    return


@app.cell
def _():
    def stringify_num(cap:int, x:int=1, cumulative:str=".") -> str:

        if len(cumulative) < cap:
            cumulative += str(x)
            x += 1
            stringify_num(cap, x, cumulative)

        return str(cumulative)

    def champernownes_constant(cap: int)  -> int:

        big_num = "." + "".join(map(str, range(1, cap)))
        ans = 1

        for i in range(1, 7):
            ans *= int(big_num[10**i])

        return ans

    print(champernownes_constant(1000000))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [41 | Pandigital Prime](https:///projecteuler.net/problem=41)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    We shall say that an $n$-digit number is pandigital if it makes use of all the digits $1$ to $n$ exactly once. For example, $2143$ is a $4$-digit pandigital and is also prime.
    What is the largest $n$-digit pandigital prime that exists?
    """)
    return


@app.cell
def _(isprime, permutations):
    def pandigital_prime():

        for num in range(10, 1, -1):

            interest_perms = list(permutations("".join(map(str, range(1, num)))))
            interest_nums = [int("".join(num)) for num in interest_perms]
            primes = [num for num in interest_nums if isprime(num)]

            if primes:
                return sorted(primes)[-1]

    pandigital_prime()
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [42 | Coded Triangle Numbers](https:///projecteuler.net/problem=42)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The $nth$ term of the sequence of triangle numbers is given by, $t_n = \frac12n(n+1)$; so the first ten triangle numbers are:
    $$1, 3, 6, 10, 15, 21, 28, 36, 45, 55, \dots$$
    By converting each letter in a word to a number corresponding to its alphabetical position and adding these values we form a word value. For example, the word value for SKY is $19 + 11 + 25 = 55 = t_{10}$. If the word value is a triangle number then we shall call the word a triangle word.
    Using words.txt (right click and 'Save Link/Target As...'), a 16K text file containing nearly two-thousand common English words, how many are triangle words?
    """)
    return


@app.cell
def _(Path):
    def score_word(word) -> int:
        score = 0
        for char in word.lower():
            score +=  ord(char) - ord("a") + 1
        return score

    def triangular_number_generator(n):
        """
        Generates a list of triangular numbers up to length n.
        """
        ret_list = []
        for i in range(1, n + 1):
            ret_list.append(int((i * .5) * (i + 1)))
        return ret_list

    def coded_triangle_numbers():
        triangle_nums = set(triangular_number_generator(20))
        words = Path("data\\words.txt").read_text()
        words_list = words[1:].split(sep="\",\"")

        ret_list = []

        for word in words_list:
            if score_word(word) in triangle_nums:
                ret_list.append(word)

        return ret_list

    print(len(coded_triangle_numbers()))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [43 | Sub-string Divisibility](https:///projecteuler.net/problem=43)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The number, $1406357289$, is a $0$ to $9$ pandigital number because it is made up of each of the digits $0$ to $9$ in some order, but it also has a rather interesting sub-string divisibility property.

    Let $d_1$ be the $1st$ digit, $d_2$ be the $2nd$ digit, and so on. In this way, we note the following:

    $d_2d_3d_4=406$ is divisible by $2$<br>
    $d_3d_4d_5=063$ is divisible by $3$<br>
    $d_4d_5d_6=635$ is divisible by $5$<br>
    $d_5d_6d_7=357$ is divisible by $7$<br>
    $d_6d_7d_8=572$ is divisible by $11$<br>
    $d_7d_8d_9=728$ is divisible by $13$<br>
    $d_8d_9d_{10}=289$ is divisible by $17$<br>

    Find the sum of all $0$ to $9$ pandigital numbers with this property.
    """)
    return


@app.cell
def _(permutations):
    def sub_string_divisibile(number:int) -> bool:

        sub_divisors = [2, 3, 5, 7, 11, 13, 17]
        str_num = str(number)
        check = 0

        for i in range(1, 8):
            check += int(str_num[i:i + 3]) % sub_divisors[i - 1]

        return check == 0

    def get_pandigital_sub_div():
        base_pandigital = list(map(str, range(0,10)))
        all_permutations = [int("".join(num)) for num in list(permutations(base_pandigital))]
        pandigital_divisibles = [num for num in all_permutations if sub_string_divisibile(num)]
        return pandigital_divisibles

    print(sum(get_pandigital_sub_div()))
    print(get_pandigital_sub_div())
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [44 | Pentagon Numbers](https:///projecteuler.net/problem=44)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Pentagonal numbers are generated by the formula, $P_n=n(3n-1)/2$. The first ten pentagonal numbers are:
    $$1, 5, 12, 22, 35, 51, 70, 92, 117, 145, \dots$$
    It can be seen that $P_4 + P_7 = 22 + 70 = 92 = P_8$. However, their difference, $70 - 22 = 48$, is not pentagonal.
    Find the pair of pentagonal numbers, $P_j$ and $P_k$, for which their sum and difference are pentagonal and $D = |P_k - P_j|$ is minimised; what is the value of $D$?
    """)
    return


@app.cell
def _(pp):
    def pentagonal_number_generator(n: int) -> set[int]:
        """
        Generates a list of pentagonal numbers up to length n.
        """
        ret_list = []
        for i in range(1, n + 1):
            ret_list.append(int((i*(3*i - 1))/2))
        return set(ret_list)


    pentagonal_nums = pentagonal_number_generator(5000)
    ret_dict = {}

    for x in pentagonal_nums:
        for y in pentagonal_nums:
            if abs(x - y) in pentagonal_nums and x + y in pentagonal_nums:
                ret_dict[abs(x - y)] = {"x": x,
                                        "y": y,}
    pp(ret_dict)
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [45 | Triangular, Pentagonal, and Hexagonal](https:///projecteuler.net/problem=45)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    <p>Triangle, pentagonal, and hexagonal numbers are generated by the following formulae:</p>

    Triangle = $T_{n}=n(n+1)/2$ = $1,3,6,10,15,…$<br>
    Pentagonal = $P_{n}=n(3n-1)/2$ = $1,5,12,22,35,…$<br>
    Hexagonal = $H_{n}=n(2n-1)$ = $1,6,15,28,45,…$<br>

    It can be verified that $T_{285}$ = $P_{165}$ = $H_{143}$ = $40755$.</p>

    Find the next triangle number that is also pentagonal and hexagonal.</p>
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
 
    """)
    return


@app.cell
def geometric_number_generator():
    def geometric_number_generator(length: int, type: str) -> list[int]:
        """
        Docstring for geometric_number_generator

        :param length: length of returned list
            :param type: triangular - generates triangular numbers up to length n
            :param type: pentagonal - generates pentagonal numbers up to length n
            :param type: hexagonal - generates hexagonal numbers up to length n

        """
        ret_list = []

        for i in range(1, length + 1):
            match type:
                case "triangular":
                    ret_list.append(int((i * .5) * (i + 1)))
                case "pentagonal":
                    ret_list.append(int((i*(3*i - 1))/2))
                case "hexagonal":
                    ret_list.append(int((i*(2*i - 1))))
        return ret_list

    def geometric_identities():
        triangles = geometric_number_generator(length=500000, type="triangular")
        pentagonals = set(geometric_number_generator(length=500000, type="pentagonal"))
        hexagonals =  set(geometric_number_generator(length=500000, type="hexagonal"))

        for num in triangles[285:]:
            if num in pentagonals and num in hexagonals:
                return num

    print(geometric_identities())
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [46 | Goldbach's Other Conjecture](https:///projecteuler.net/problem=46)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    It was proposed by Christian Goldbach that every odd composite number can be written as the sum of a prime and twice a square.
    $$\begin{align}
    9 = 7 + 2 \times 1^2\\
    15 = 7 + 2 \times 2^2\\
    21 = 3 + 2 \times 3^2\\
    25 = 7 + 2 \times 3^2\\
    27 = 19 + 2 \times 2^2\\
    33 = 31 + 2 \times 1^2
    \end{align}$$
    It turns out that the conjecture was false.
    What is the smallest odd composite that cannot be written as the sum of a prime and twice a square?
    """)
    return


@app.cell
def _(isprime, isqrt):
    def goldbachs_other_conjecture():

        composites = [x for x in range(3, 50000, 2) if not isprime(x)]

        for composite in composites:
            count = 0

            for x in range(1, isqrt(composite // 2) + 1):

                if isprime(composite - 2*(x**2)):
                    count += 1
                    break

            if count == 0:
                return composite

    print(goldbachs_other_conjecture())
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [47 | Distinct Primes Factors](https:///projecteuler.net/problem=47)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The first two consecutive numbers to have two distinct prime factors are:
    $$\begin{align}
    14 = 2 \times 7\\
    15 = 3 \times 5.
    \end{align}$$
    The first three consecutive numbers to have three distinct prime factors are:
    $$\begin{align}
    644 = 2^2 \times 7 \times 23\\
    645 = 3 \times 5 \times 43\\
    646 = 2 \times 17 \times 19.
    \end{align}$$
    Find the first four consecutive integers to have four distinct prime factors each. What is the first of these numbers?
    """)
    return


@app.cell
def _(prime, primerange, sqrt):
    def distinct_prime_factors(limit):
        primes = set(primerange(int(prime(5000)) + 1))


        for i in range(1, limit):
            a = find_factors(i)
            b = find_factors(i + 1)
            c = find_factors(i + 2)
            d = find_factors(i + 3)

            if len(primes & a) > 3 and len(primes & b) > 3 and len(primes & c) > 3 and len(primes & d) > 3:
                return i, i + 1, i + 2, i + 3

    def find_factors(n):
        factors = set() # Use a set to avoid duplicate factors, e.g., for perfect squares
        for i in range(1, int(sqrt(n)) + 1):
            if n % i == 0:
                factors.add(i)
                factors.add(n // i)
        return factors # Convert to a sorted list for ordered output


    print(distinct_prime_factors(500000))
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [48 | Self Powers](https:///projecteuler.net/problem=48)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The series, $1^1 + 2^2 + 3^3 + \cdots + 10^{10} = 10405071317$.
    Find the last ten digits of the series, $1^1 + 2^2 + 3^3 + \cdots + 1000^{1000}$.
    """)
    return


@app.cell
def _():
    def self_powers(limit):
        total = 0
        for i in range(1, limit + 1):
            total += i**i
        return total

    print(str(self_powers(1000))[-10:])
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [49 | Prime Permutations](https:///projecteuler.net/problem=49)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The arithmetic sequence, $1487, 4817, 8147$, in which each of the terms increases by $3330$, is unusual in two ways: (i) each of the three terms are prime, and, (ii) each of the $4$-digit numbers are permutations of one another.
    There are no arithmetic sequences made up of three $1$-, $2$-, or $3$-digit primes, exhibiting this property, but there is one other $4$-digit increasing sequence.
    What $12$-digit number do you form by concatenating the three terms in this sequence?
    """)
    return


@app.cell
def _(prime, primerange):
    def get_arithmetic_prime_permutations():
        # start with primes of 4 digits

        primes = set(primerange(1000, 10000))
        narrow_list = []

        # take permutations of each and test membership to create short list
        for prime_no in primes:
            next = prime_no + 3330 # type: ignore
            nnext = prime_no + 3330*2 # type: ignore

            # test permutation and prime membership
            are_permutations = sorted(str(prime)) == sorted(str(next)) == sorted(str(nnext))
            are_primes = next in primes and nnext in primes

            if are_permutations and are_primes:
                narrow_list.append([prime, next, nnext])

        return "".join(map(str, sorted(narrow_list)[1]))

    print(get_arithmetic_prime_permutations())
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### [50 | Consecutive Prime Sum](https:///projecteuler.net/problem=50)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    The prime $41$, can be written as the sum of six consecutive primes:
    $$41 = 2 + 3 + 5 + 7 + 11 + 13.$$
    This is the longest sum of consecutive primes that adds to a prime below one-hundred.
    The longest sum of consecutive primes below one-thousand that adds to a prime, contains $21$ terms, and is equal to $953$.
    Which prime, below one-million, can be written as the sum of the most consecutive primes?
    """)
    return


@app.cell
def _(isprime, pp, primerange):
    def consecutive_prime_sum(limit:int):

        primes = list(primerange(limit))
        max_length = 0
        max_prime = 0

        # generate permutations of prime ranges
        for i in range(len(primes)):
            range_sum = 0   
            for x in range(i, len(primes)):
                range_sum += primes[x] # type: ignore
                range_len = x - i + 1

                if range_sum > limit or range_len <= max_length:
                    break

                if isprime(range_sum):
                    max_prime = range_sum
                    max_length = range_len

        return {"length": max_length,
                "prime": max_prime}

    pp(consecutive_prime_sum(10))
    pp(consecutive_prime_sum(100))
    pp(consecutive_prime_sum(1000))
    pp(consecutive_prime_sum(10000))
    pp(consecutive_prime_sum(100000))
    pp(consecutive_prime_sum(1000000))
    return


if __name__ == "__main__":
    app.run()
