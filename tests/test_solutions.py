import sys
from pathlib import Path
import pytest

# Ensure solutions can be imported
sys.path.insert(0, str(Path(__file__).parent.parent))

from solutions import (
    problem_001,
    problem_002,
    problem_003,
    problem_008,
    problem_009,
    problem_010,
    problem_011,
    problem_012,
    problem_013,
    problem_014,
    problem_015,
    problem_016,
    problem_017,
    problem_018,
    problem_019,
    problem_020,
    problem_021,
    problem_022,
    problem_023,
    problem_024,
    problem_025,
    problem_026,
    problem_027,
    problem_028,
)

def test_problem_001():
    # Test example given in problem description
    assert problem_001.solve(10) == 23
    # Test full answer
    assert problem_001.solve(1000) == 233168

def test_problem_002():
    # Test small limit (2 + 8 + 34 = 44)
    assert problem_002.solve(100) == 44
    # Test full answer below 4,000,000
    assert problem_002.solve(4_000_000) == 4613732

def test_problem_003():
    # Test example given in problem description (13195 -> 29)
    assert problem_003.solve(13195) == 29
    # Test target number 600851475143 -> 6857
    assert problem_003.solve(600851475143) == 6857

def test_problem_008():
    # Test example given in problem description (4 adjacent digits -> 5832)
    assert problem_008.solve(4) == 5832
    # Test target problem (13 adjacent digits)
    assert problem_008.solve(13) == 23514624000

def test_problem_009():
    assert problem_009.solve() == 31875000

def test_problem_010():
    # Test example given in problem description (primes below 10 -> 17)
    assert problem_010.solve(10) == 17
    # Test target problem (primes below 2,000,000)
    assert problem_010.solve(2_000_000) == 142913828922

def test_problem_011():
    # Verify the target problem answer
    assert problem_011.solve() == 70600674

def test_problem_012():
    # Test example given in problem description (over 5 divisors -> 28)
    assert problem_012.solve(5) == 28
    # Test target problem (over 500 divisors)
    assert problem_012.solve(500) == 76576500

def test_problem_013():
    # Test target problem: first 10 digits of the 100 50-digit numbers sum
    assert problem_013.solve(10) == 5537376230

def test_problem_014():
    # Test example: starting with 13 generates 10 terms (starts below 20 produce 9 for 13 or similar)
    # Target problem: starting number under one million
    assert problem_014.solve(1_000_000) == 837799

def test_problem_015():
    # Test example: 2x2 grid has 6 routes
    assert problem_015.solve(2) == 6
    # Target problem: 20x20 grid
    assert problem_015.solve(20) == 137846528820



def test_problem_016():
    assert problem_016.solve() == 1366

def test_problem_017():
    # Test example: 1 to 5 -> 19
    assert problem_017.solve(5) == 19
    # Test specific word lengths from problem description
    assert len(problem_017.number_to_words(342)) == 23
    assert len(problem_017.number_to_words(115)) == 20
    # Test full target problem 1 to 1000
    assert problem_017.solve(1000) == 21124

def test_problem_018():
    example = """
    3
    7 4
    2 4 6
    8 5 9 3
    """
    # Test example triangle from problem description
    assert problem_018.solve(example) == 23
    # Test full 15-row triangle
    assert problem_018.solve() == 1074

def test_problem_019():
    # Test counting first-of-the-month Sundays during the 20th century (1901 to 2000)
    assert problem_019.solve(1901, 2000) == 171

def test_problem_020():
    assert problem_020.solve() == 648

def test_problem_021():
    # Test example given in problem description (d(220) = 284, d(284) = 220)
    assert problem_021.sum_proper_divisors(220) == 284
    assert problem_021.sum_proper_divisors(284) == 220
    # Test full sum of amicable numbers under 10000
    assert problem_021.solve(10000) == 31626

def test_problem_022():
    # Test alphabetical value example (COLIN -> 53) and 938th name in dataset
    assert problem_022.alphabetical_value("COLIN") == 53
    sorted_names = sorted(problem_022.load_names())
    assert sorted_names[937] == "COLIN"
    assert 938 * problem_022.alphabetical_value(sorted_names[937]) == 49714
    # Test full total of name scores in p022_names.txt
    assert problem_022.solve() == 871198282

def test_problem_023():
    # Smallest abundant number is 12; smallest sum of two abundant numbers is 24
    assert problem_023.abundant_numbers(12) == [12]
    assert problem_023.solve(24) == sum(range(1, 24))
    # Test full sum of positive integers that cannot be written as sum of two abundant numbers
    assert problem_023.solve() == 4179871

def test_problem_024():
    # Test example lexicographic permutations of 0, 1, 2
    expected_012 = ["012", "021", "102", "120", "201", "210"]
    assert [problem_024.solve("012", pos) for pos in range(1, 7)] == expected_012
    # Test millionth lexicographic permutation of digits 0..9
    assert problem_024.solve() == "2783915460"

def test_problem_025():
    # Test examples: F_1 = 1 (1 digit), F_7 = 13 (2 digits), F_12 = 144 (3 digits)
    assert problem_025.solve(1) == 1
    assert problem_025.solve(2) == 7
    assert problem_025.solve(3) == 12
    # Test first Fibonacci number to contain 1000 digits
    assert problem_025.solve(1000) == 4782

def test_problem_026():
    # Test examples from problem description: 1/2 terminating, 1/3 -> 1, 1/6 -> 1, 1/7 -> 6
    assert problem_026.recurring_cycle_length(2) == 0
    assert problem_026.recurring_cycle_length(3) == 1
    assert problem_026.recurring_cycle_length(6) == 1
    assert problem_026.recurring_cycle_length(7) == 6
    assert problem_026.solve(10) == 7
    # Test target d < 1000
    assert problem_026.solve(1000) == 983

def test_problem_027():
    # Test examples given in problem description
    assert problem_027.consecutive_prime_count(1, 41) == 40
    assert problem_027.consecutive_prime_count(-79, 1601) == 80
    # Test target |a| < 1000 and |b| <= 1000
    assert problem_027.solve(1000, 1000) == -59231

def test_problem_028():
    # Test 1x1 and 5x5 examples from problem description
    assert problem_028.solve(1) == 1
    assert problem_028.solve(5) == 101
    # Test 1001x1001 spiral
    assert problem_028.solve(1001) == 669171001









