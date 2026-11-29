import math


def extraction_digits(num: int):
    n = num

    while n > 0:
        last_digit = n % 10
        print("extracted digits -> ", last_digit)

        n = n // 10  ## floor division


def count_digits(num: int):
    """
    time complexity -> O(log base 10 (N))
    space complexity -> O(1)
    """
    count = 0
    n = num

    while n > 0:
        n = n // 10  ## floor division
        count += 1

    return count


def count_digits_logarithm(num):
    """
    time complexity -> O(log base 10 (N))
    space complexity -> O(1)
    """
    return int(math.log10(num) + 1)


def reverse_digits(num: int):
    """
    time complexity -> O(log base 10 (N))
    space complexity -> O(1)
    """
    n = num
    reverse_digit = 0

    while n > 0:
        last_digit = n % 10
        reverse_digit = (reverse_digit * 10) + last_digit
        n = n // 10

    return reverse_digit


def check_palindrome(num: int):
    """
    time complexity -> O(log base 10 (N))
    space complexity -> O(1)
    """
    return num == reverse_digits(num)


def armstrong_number(num: int):
    """
    time complexity -> O(log base 10 (N))
    space complexity -> O(1)

    armstrong nums -> 153, 370, 371, 407, 1634, 8208, 9474
    """

    n = num
    total_digits = len(str(num))
    res = 0

    while n > 0:
        last_digit = n % 10
        res = res + (last_digit ** total_digits)
        n = n // 10

    return res == num


def factors_of_num_brute_force_solution(num: int):
    """
    time complexity -> O(N)
    space complexity -> O(N)
    """

    n = num
    factors = []

    for i in range(1, n + 1):
        if n % i == 0:
            factors.append(i)

    return factors


def factors_of_num_better_solution(num: int):
    """
    time complexity -> O(N/2) or almost O(N)
    space complexity -> O(N)
    """

    n = num
    factors = []

    for i in range(1, (n // 2) + 1):
        if n % i == 0:
            factors.append(i)

    factors.append(num)

    return factors


def factors_of_num_optimal_solution(num: int):
    """
    time complexity -> O(sqrt of N) + O(NLog N)
    space complexity -> O(N)
    """
    n = num
    factors = []

    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            factors.append(i)
            if n // i is not i:
                factors.append(n // i)

    factors.sort()

    return factors


def is_prime_number(num: int):
    """
    time complexity -> O(sqrt of N) + O(NLog N)
    space complexity -> O(N)
    """
    n = num
    factors = []

    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            factors.append(i)
            if i is not n // i:
                factors.append(n // i)

    factors.sort()

    return len(factors) == 2


if __name__ == "__main__":
    extraction_digits(1230)
    print(count_digits(2123))

    print(count_digits_logarithm(1111173))

    print(reverse_digits(87654321))

    print(check_palindrome(123), check_palindrome(12321))

    print(armstrong_number(9474))

    print(factors_of_num_brute_force_solution(20))
    print(factors_of_num_better_solution(10))
    print(factors_of_num_optimal_solution(36))
    print(is_prime_number(11))
