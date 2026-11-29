from basic_maths.extraction_digits import (
    count_digits,
    extraction_digits,
    count_digits_logarithm,
    reverse_digits,
    check_palindrome,
    armstrong_number,
    factors_of_num_brute_force_solution,
    factors_of_num_better_solution,
    factors_of_num_optimal_solution,
    is_prime_number
)


if __name__ == '__main__':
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
