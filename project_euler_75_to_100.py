
import marimo

app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""#### [75 | Singular Integer Right Triangles](https:///projecteuler.net/problem=75)""")
    return

@app.cell
def _(mo):
    mo.md(r"""It turns out that $\pu{12 cm}$ is the smallest length of wire that can be bent to form an integer sided right angle triangle in exactly one way, but there are many more examples.

$\pu{\mathbf{12} \mathbf{cm}}$: $(3,4,5)$
$\pu{\mathbf{24} \mathbf{cm}}$: $(6,8,10)$
$\pu{\mathbf{30} \mathbf{cm}}$: $(5,12,13)$
$\pu{\mathbf{36} \mathbf{cm}}$: $(9,12,15)$
$\pu{\mathbf{40} \mathbf{cm}}$: $(8,15,17)$
$\pu{\mathbf{48} \mathbf{cm}}$: $(12,16,20)$
In contrast, some lengths of wire, like $\pu{20 cm}$, cannot be bent to form an integer sided right angle triangle, and other lengths allow more than one solution to be found; for example, using $\pu{120 cm}$ it is possible to form exactly three different integer sided right angle triangles.

$\pu{\mathbf{120} \mathbf{cm}}$: $(30,40,50)$, $(20,48,52)$, $(24,45,51)$

Given that $L$ is the length of the wire, for how many values of $L \le 1\,500\,000$ can exactly one integer sided right angle triangle be formed?

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [76 | Counting Summations](https:///projecteuler.net/problem=76)""")
    return

@app.cell
def _(mo):
    mo.md(r"""It is possible to write five as a sum in exactly six different ways:
$$\begin{align}
4 + 1\\
3 + 2\\
3 + 1 + 1\\
2 + 2 + 1\\
2 + 1 + 1 + 1\\
1 + 1 + 1 + 1 + 1
\end{align}$$
How many different ways can one hundred be written as a sum of at least two positive integers?

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [77 | Prime Summations](https:///projecteuler.net/problem=77)""")
    return

@app.cell
def _(mo):
    mo.md(r"""It is possible to write ten as the sum of primes in exactly five different ways:
$$\begin{align}
7 + 3\\
5 + 5\\
5 + 3 + 2\\
3 + 3 + 2 + 2\\
2 + 2 + 2 + 2 + 2
\end{align}$$
What is the first value which can be written as the sum of primes in over five thousand different ways?

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [78 | Coin Partitions](https:///projecteuler.net/problem=78)""")
    return

@app.cell
def _(mo):
    mo.md(r"""Let $p(n)$ represent the number of different ways in which $n$ coins can be separated into piles. For example, five coins can be separated into piles in exactly seven different ways, so $p(5)=7$.

OOOOO
OOOO   O
OOO   OO
OOO   O   O
OO   OO   O
OO   O   O   O
O   O   O   O   O

Find the least value of $n$ for which $p(n)$ is divisible by one million.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [79 | Passcode Derivation](https:///projecteuler.net/problem=79)""")
    return

@app.cell
def _(mo):
    mo.md(r"""A common security method used for online banking is to ask the user for three random characters from a passcode. For example, if the passcode was 531278, they may ask for the 2nd, 3rd, and 5th characters; the expected reply would be: 317.
The text file, keylog.txt, contains fifty successful login attempts.
Given that the three characters are always asked for in order, analyse the file so as to determine the shortest possible secret passcode of unknown length.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [80 | Square Root Digital Expansion](https:///projecteuler.net/problem=80)""")
    return

@app.cell
def _(mo):
    mo.md(r"""It is well known that if the square root of a natural number is not an integer, then it is irrational. The decimal expansion of such square roots is infinite without any repeating pattern at all.
The square root of two is $1.41421356237309504880\cdots$, and the digital sum of the first one hundred decimal digits is $475$.
For the first one hundred natural numbers, find the total of the digital sums of the first one hundred decimal digits for all the irrational square roots.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [81 | Path Sum: Two Ways](https:///projecteuler.net/problem=81)""")
    return

@app.cell
def _(mo):
    mo.md(r"""In the $5$ by $5$ matrix below, the minimal path sum from the top left to the bottom right, by only moving to the right and down, is indicated in bold red and is equal to $2427$.

$$
\begin{pmatrix}
\color{red}{131}  673  234  103  18\\
\color{red}{201}  \color{red}{96}  \color{red}{342}  965  150\\
630  803  \color{red}{746}  \color{red}{422}  111\\
537  699  497  \color{red}{121}  956\\
805  732  524  \color{red}{37}  \color{red}{331}
\end{pmatrix}
$$

Find the minimal path sum from the top left to the bottom right by only moving right and down in matrix.txt (right click and "Save Link/Target As..."), a 31K text file containing an $80$ by $80$ matrix.
""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [82 | Path Sum: Three Ways](https:///projecteuler.net/problem=82)""")
    return

@app.cell
def _(mo):
    mo.md(r"""NOTE: This problem is a more challenging version of Problem 81.
The minimal path sum in the $5$ by $5$ matrix below, by starting in any cell in the left column and finishing in any cell in the right column, and only moving up, down, and right, is indicated in red and bold; the sum is equal to $994$.

$$
\begin{pmatrix}
131  673  \color{red}{234}  \color{red}{103}  \color{red}{18}\\
\color{red}{201}  \color{red}{96}  \color{red}{342}  965  150\\
630  803  746  422  111\\
537  699  497  121  956\\
805  732  524  37  331
\end{pmatrix}
$$

Find the minimal path sum from the left column to the right column in matrix.txt (right click and "Save Link/Target As..."), a 31K text file containing an $80$ by $80$ matrix.
""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [83 | Path Sum: Four Ways](https:///projecteuler.net/problem=83)""")
    return

@app.cell
def _(mo):
    mo.md(r"""NOTE: This problem is a significantly more challenging version of Problem 81.
In the $5$ by $5$ matrix below, the minimal path sum from the top left to the bottom right, by moving left, right, up, and down, is indicated in bold red and is equal to $2297$.

$$
\begin{pmatrix}
\color{red}{131}  673  \color{red}{234}  \color{red}{103}  \color{red}{18}\\
\color{red}{201}  \color{red}{96}  \color{red}{342}  965  \color{red}{150}\\
630  803  746  \color{red}{422}  \color{red}{111}\\
537  699  497  \color{red}{121}  956\\
805  732  524  \color{red}{37}  \color{red}{331}
\end{pmatrix}
$$

Find the minimal path sum from the top left to the bottom right by moving left, right, up, and down in matrix.txt (right click and "Save Link/Target As..."), a 31K text file containing an $80$ by $80$ matrix.
""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [84 | Monopoly Odds](https:///projecteuler.net/problem=84)""")
    return

@app.cell
def _(mo):
    mo.md(r"""In the game, Monopoly, the standard board is set up in the following way:



A player starts on the GO square and adds the scores on two 6-sided dice to determine the number of squares they advance in a clockwise direction. Without any further rules we would expect to visit each square with equal probability: 2.5%. However, landing on G2J (Go To Jail), CC (community chest), and CH (chance) changes this distribution.
In addition to G2J, and one card from each of CC and CH, that orders the player to go directly to jail, if a player rolls three consecutive doubles, they do not advance the result of their 3rd roll. Instead they proceed directly to jail.
At the beginning of the game, the CC and CH cards are shuffled. When a player lands on CC or CH they take a card from the top of the respective pile and, after following the instructions, it is returned to the bottom of the pile. There are sixteen cards in each pile, but for the purpose of this problem we are only concerned with cards that order a movement; any instruction not concerned with movement will be ignored and the player will remain on the CC/CH square.
Community Chest (2/16 cards):
Advance to GO
Go to JAIL

Chance (10/16 cards):
Advance to GO
Go to JAIL
Go to C1
Go to E3
Go to H2
Go to R1
Go to next R (railway company)
Go to next R
Go to next U (utility company)
Go back 3 squares.

The heart of this problem concerns the likelihood of visiting a particular square. That is, the probability of finishing at that square after a roll. For this reason it should be clear that, with the exception of G2J for which the probability of finishing on it is zero, the CH squares will have the lowest probabilities, as 5/8 request a movement to another square, and it is the final square that the player finishes at on each roll that we are interested in. We shall make no distinction between "Just Visiting" and being sent to JAIL, and we shall also ignore the rule about requiring a double to "get out of jail", assuming that they pay to get out on their next turn.
By starting at GO and numbering the squares sequentially from 00 to 39 we can concatenate these two-digit numbers to produce strings that correspond with sets of squares.
Statistically it can be shown that the three most popular squares, in order, are JAIL (6.24%) = Square 10, E3 (3.18%) = Square 24, and GO (3.09%) = Square 00. So these three most popular squares can be listed with the six-digit modal string: 102400.
If, instead of using two 6-sided dice, two 4-sided dice are used, find the six-digit modal string.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [85 | Counting Rectangles](https:///projecteuler.net/problem=85)""")
    return

@app.cell
def _(mo):
    mo.md(r"""By counting carefully it can be seen that a rectangular grid measuring $3$ by $2$ contains eighteen rectangles:


Although there exists no rectangular grid that contains exactly two million rectangles, find the area of the grid with the nearest solution.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [86 | Cuboid Route](https:///projecteuler.net/problem=86)""")
    return

@app.cell
def _(mo):
    mo.md(r"""A spider, S, sits in one corner of a cuboid room, measuring $6$ by $5$ by $3$, and a fly, F, sits in the opposite corner. By travelling on the surfaces of the room the shortest "straight line" distance from S to F is $10$ and the path is shown on the diagram.


However, there are up to three "shortest" path candidates for any given cuboid and the shortest route doesn't always have integer length.
It can be shown that there are exactly $2060$ distinct cuboids, ignoring rotations, with integer dimensions, up to a maximum size of $M$ by $M$ by $M$, for which the shortest route has integer length when $M = 100$. This is the least value of $M$ for which the number of solutions first exceeds two thousand; the number of solutions when $M = 99$ is $1975$.
Find the least value of $M$ such that the number of solutions first exceeds one million.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [87 | Prime Power Triples](https:///projecteuler.net/problem=87)""")
    return

@app.cell
def _(mo):
    mo.md(r"""The smallest number expressible as the sum of a prime square, prime cube, and prime fourth power is $28$. In fact, there are exactly four numbers below fifty that can be expressed in such a way:
$$\begin{align}
28 = 2^2 + 2^3 + 2^4\\
33 = 3^2 + 2^3 + 2^4\\
49 = 5^2 + 2^3 + 2^4\\
47 = 2^2 + 3^3 + 2^4
\end{align}$$
How many numbers below fifty million can be expressed as the sum of a prime square, prime cube, and prime fourth power?

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [88 | Product-sum Numbers](https:///projecteuler.net/problem=88)""")
    return

@app.cell
def _(mo):
    mo.md(r"""A natural number, $N$, that can be written as the sum and product of a given set of at least two natural numbers, $\{a_1, a_2, \dots, a_k\}$ is called a product-sum number: $N = a_1 + a_2 + \cdots + a_k = a_1 \times a_2 \times \cdots \times a_k$.
For example, $6 = 1 + 2 + 3 = 1 \times 2 \times 3$.
For a given set of size, $k$, we shall call the smallest $N$ with this property a minimal product-sum number. The minimal product-sum numbers for sets of size, $k = 2, 3, 4, 5$, and $6$ are as follows.

$k=2$: $4 = 2 \times 2 = 2 + 2$
$k=3$: $6 = 1 \times 2 \times 3 = 1 + 2 + 3$
$k=4$: $8 = 1 \times 1 \times 2 \times 4 = 1 + 1 + 2 + 4$
$k=5$: $8 = 1 \times 1 \times 2 \times 2 \times 2 = 1 + 1 + 2 + 2 + 2$$k=6$: $12 = 1 \times 1 \times 1 \times 1 \times 2 \times 6 = 1 + 1 + 1 + 1 + 2 + 6$
Hence for $2 \le k \le 6$, the sum of all the minimal product-sum numbers is $4+6+8+12 = 30$; note that $8$ is only counted once in the sum.
In fact, as the complete set of minimal product-sum numbers for $2 \le k \le 12$ is $\{4, 6, 8, 12, 15, 16\}$, the sum is $61$.
What is the sum of all the minimal product-sum numbers for $2 \le k \le 12000$?

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [89 | Roman Numerals](https:///projecteuler.net/problem=89)""")
    return

@app.cell
def _(mo):
    mo.md(r"""For a number written in Roman numerals to be considered valid there are basic rules which must be followed. Even though the rules allow some numbers to be expressed in more than one way there is always a "best" way of writing a particular number.
For example, it would appear that there are at least six ways of writing the number sixteen:
IIIIIIIIIIIIIIII
VIIIIIIIIIII
VVIIIIII
XIIIIII
VVVI
XVI
However, according to the rules only XIIIIII and XVI are valid, and the last example is considered to be the most efficient, as it uses the least number of numerals.
The 11K text file, roman.txt (right click and 'Save Link/Target As...'), contains one thousand numbers written in valid, but not necessarily minimal, Roman numerals; see About... Roman Numerals for the definitive rules for this problem.
Find the number of characters saved by writing each of these in their minimal form.
Note: You can assume that all the Roman numerals in the file contain no more than four consecutive identical units.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [90 | Cube Digit Pairs](https:///projecteuler.net/problem=90)""")
    return

@app.cell
def _(mo):
    mo.md(r"""Each of the six faces on a cube has a different digit ($0$ to $9$) written on it; the same is done to a second cube. By placing the two cubes side-by-side in different positions we can form a variety of $2$-digit numbers.

For example, the square number $64$ could be formed:




In fact, by carefully choosing the digits on both cubes it is possible to display all of the square numbers below one-hundred: $01$, $04$, $09$, $16$, $25$, $36$, $49$, $64$, and $81$.

For example, one way this can be achieved is by placing $\{0, 5, 6, 7, 8, 9\}$ on one cube and $\{1, 2, 3, 4, 8, 9\}$ on the other cube.

However, for this problem we shall allow the $6$ or $9$ to be turned upside-down so that an arrangement like $\{0, 5, 6, 7, 8, 9\}$ and $\{1, 2, 3, 4, 6, 7\}$ allows for all nine square numbers to be displayed; otherwise it would be impossible to obtain $09$.

In determining a distinct arrangement we are interested in the digits on each cube, not the order.

$\{1, 2, 3, 4, 5, 6\}$ is equivalent to $\{3, 6, 4, 1, 2, 5\}$
$\{1, 2, 3, 4, 5, 6\}$ is distinct from $\{1, 2, 3, 4, 5, 9\}$

But because we are allowing $6$ and $9$ to be reversed, the two distinct sets in the last example both represent the extended set $\{1, 2, 3, 4, 5, 6, 9\}$ for the purpose of forming $2$-digit numbers.

How many distinct arrangements of the two cubes allow for all of the square numbers to be displayed?
""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [91 | Right Triangles with Integer Coordinates](https:///projecteuler.net/problem=91)""")
    return

@app.cell
def _(mo):
    mo.md(r"""The points $P(x_1, y_1)$ and $Q(x_2, y_2)$ are plotted at integer co-ordinates and are joined to the origin, $O(0,0)$, to form $\triangle OPQ$.




There are exactly fourteen triangles containing a right angle that can be formed when each co-ordinate lies between $0$ and $2$ inclusive; that is, $0 \le x_1, y_1, x_2, y_2 \le 2$.




Given that $0 \le x_1, y_1, x_2, y_2 \le 50$, how many right triangles can be formed?
""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [92 | Square Digit Chains](https:///projecteuler.net/problem=92)""")
    return

@app.cell
def _(mo):
    mo.md(r"""A number chain is created by continuously adding the square of the digits in a number to form a new number until it has been seen before.
For example,
$$\begin{align}
44 \to 32 \to 13 \to 10 \to \mathbf 1 \to \mathbf 1\\
85 \to \mathbf{89} \to 145 \to 42 \to 20 \to 4 \to 16 \to 37 \to 58 \to \mathbf{89}
\end{align}$$
Therefore any chain that arrives at $1$ or $89$ will become stuck in an endless loop. What is most amazing is that EVERY starting number will eventually arrive at $1$ or $89$.
How many starting numbers below ten million will arrive at $89$?

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [93 | Arithmetic Expressions](https:///projecteuler.net/problem=93)""")
    return

@app.cell
def _(mo):
    mo.md(r"""By using each of the digits from the set, $\{1, 2, 3, 4\}$, exactly once, and making use of the four arithmetic operations ($+, -, \times, /$) and brackets/parentheses, it is possible to form different positive integer targets.
For example,
$$\begin{align}
8 = (4 \times (1 + 3)) / 2\\
14 = 4 \times (3 + 1 / 2)\\
19 = 4 \times (2 + 3) - 1\\
36 = 3 \times 4 \times (2 + 1)
\end{align}$$
Note that concatenations of the digits, like $12 + 34$, are not allowed.
Using the set, $\{1, 2, 3, 4\}$, it is possible to obtain thirty-one different target numbers of which $36$ is the maximum, and each of the numbers $1$ to $28$ can be obtained before encountering the first non-expressible number.
Find the set of four distinct digits, $a \lt b \lt c \lt d$, for which the longest set of consecutive positive integers, $1$ to $n$, can be obtained, giving your answer as a string: abcd.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [94 | Almost Equilateral Triangles](https:///projecteuler.net/problem=94)""")
    return

@app.cell
def _(mo):
    mo.md(r"""It is easily proved that no equilateral triangle exists with integral length sides and integral area. However, the almost equilateral triangle $5$-$5$-$6$ has an area of $12$ square units.
We shall define an almost equilateral triangle to be a triangle for which two sides are equal and the third differs by no more than one unit.
Find the sum of the perimeters of all almost equilateral triangles with integral side lengths and area and whose perimeters do not exceed one billion ($1\,000\,000\,000$).

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [95 | Amicable Chains](https:///projecteuler.net/problem=95)""")
    return

@app.cell
def _(mo):
    mo.md(r"""The proper divisors of a number are all the divisors excluding the number itself. For example, the proper divisors of $28$ are $1$, $2$, $4$, $7$, and $14$. As the sum of these divisors is equal to $28$, we call it a perfect number.
Interestingly the sum of the proper divisors of $220$ is $284$ and the sum of the proper divisors of $284$ is $220$, forming a chain of two numbers. For this reason, $220$ and $284$ are called an amicable pair.
Perhaps less well known are longer chains. For example, starting with $12496$, we form a chain of five numbers:
$$12496 \to 14288 \to 15472 \to 14536 \to 14264 (\to 12496 \to \cdots)$$
Since this chain returns to its starting point, it is called an amicable chain.
Find the smallest member of the longest amicable chain with no element exceeding one million.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [96 | Su Doku](https:///projecteuler.net/problem=96)""")
    return

@app.cell
def _(mo):
    mo.md(r"""Su Doku (Japanese meaning number place) is the name given to a popular puzzle concept. Its origin is unclear, but credit must be attributed to Leonhard Euler who invented a similar, and much more difficult, puzzle idea called Latin Squares. The objective of Su Doku puzzles, however, is to replace the blanks (or zeros) in a 9 by 9 grid in such that each row, column, and 3 by 3 box contains each of the digits 1 to 9. Below is an example of a typical starting puzzle grid and its solution grid.

     

A well constructed Su Doku puzzle has a unique solution and can be solved by logic, although it may be necessary to employ "guess and test" methods in order to eliminate options (there is much contested opinion over this). The complexity of the search determines the difficulty of the puzzle; the example above is considered easy because it can be solved by straight forward direct deduction.
The 6K text file, sudoku.txt (right click and 'Save Link/Target As...'), contains fifty different Su Doku puzzles ranging in difficulty, but all with unique solutions (the first puzzle in the file is the example above).
By solving all fifty puzzles find the sum of the 3-digit numbers found in the top left corner of each solution grid; for example, 483 is the 3-digit number found in the top left corner of the solution grid above.
""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [97 | Large Non-Mersenne Prime](https:///projecteuler.net/problem=97)""")
    return

@app.cell
def _(mo):
    mo.md(r"""The first known prime found to exceed one million digits was discovered in 1999, and is a Mersenne prime of the form $2^{6972593} - 1$; it contains exactly $2\,098\,960$ digits. Subsequently other Mersenne primes, of the form $2^p - 1$, have been found which contain more digits.
However, in 2004 there was found a massive non-Mersenne prime which contains $2\,357\,207$ digits: $28433 \times 2^{7830457} + 1$.
Find the last ten digits of this prime number.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [98 | Anagramic Squares](https:///projecteuler.net/problem=98)""")
    return

@app.cell
def _(mo):
    mo.md(r"""By replacing each of the letters in the word CARE with $1$, $2$, $9$, and $6$ respectively, we form a square number: $1296 = 36^2$. What is remarkable is that, by using the same digital substitutions, the anagram, RACE, also forms a square number: $9216 = 96^2$. We shall call CARE (and RACE) a square anagram word pair and specify further that leading zeroes are not permitted, neither may a different letter have the same digital value as another letter.
Using words.txt (right click and 'Save Link/Target As...'), a 16K text file containing nearly two-thousand common English words, find all the square anagram word pairs (a palindromic word is NOT considered to be an anagram of itself).
What is the largest square number formed by any member of such a pair?
NOTE: All anagrams formed must be contained in the given text file.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [99 | Largest Exponential](https:///projecteuler.net/problem=99)""")
    return

@app.cell
def _(mo):
    mo.md(r"""Comparing two numbers written in index form like $2^{11}$ and $3^7$ is not difficult, as any calculator would confirm that $2^{11} = 2048 \lt 3^7 = 2187$.
However, confirming that $632382^{518061} \gt 519432^{525806}$ would be much more difficult, as both numbers contain over three million digits.
Using base_exp.txt (right click and 'Save Link/Target As...'), a 22K text file containing one thousand lines with a base/exponent pair on each line, determine which line number has the greatest numerical value.
NOTE: The first two lines in the file represent the numbers in the example given above.

""")
    return

@app.cell
def _():
    return

@app.cell
def _(mo):
    mo.md(r"""#### [100 | Arranged Probability](https:///projecteuler.net/problem=100)""")
    return

@app.cell
def _(mo):
    mo.md(r"""If a box contains twenty-one coloured discs, composed of fifteen blue discs and six red discs, and two discs were taken at random, it can be seen that the probability of taking two blue discs, $P(\text{BB}) = (15/21) \times (14/20) = 1/2$.
The next such arrangement, for which there is exactly $50\%$ chance of taking two blue discs at random, is a box containing eighty-five blue discs and thirty-five red discs.
By finding the first arrangement to contain over $10^{12} = 1\,000\,000\,000\,000$ discs in total, determine the number of blue discs that the box would contain.

""")
    return

@app.cell
def _():
    return

if __name__ == "__main__":
    app.run()