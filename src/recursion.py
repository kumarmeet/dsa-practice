from typing import List


def print_n_numbers_reverse(n: int):
    """
    Tail recursion -> print first, recursive call is the LAST operation
    Output: n, n-1, ..., 1
    Time Complexity -> O(n)
    Space Complexity -> O(n) (call stack; Python has no tail-call optimization)

    :param n:
    :return:
    """
    if n == 0:
        return
    print("print n nums in reverse -> ", n)
    print_n_numbers_reverse(n - 1)


def print_n_numbers(n: int):
    """
    Head recursion -> recursive call FIRST, print happens while backtracking
    Output: 1, 2, ..., n
    Time Complexity -> O(n)
    Space Complexity -> O(n) (call stack)

    :param n:
    :return:
    """
    if n == 0:
        return
    print_n_numbers(n - 1)
    print("print n nums -> ", n)


def factorial_of_n(n: int):
    """
    Head (non-tail) recursion -> multiplication n * (...) happens after the
    recursive call returns, i.e. during backtracking
    Time Complexity -> O(n)
    Space Complexity -> O(n) (call stack)

    :param n:
    :return:
    """
    if n == 0 or n == 1:
        return 1

    return n * factorial_of_n(n - 1)


## functional recursion
def sum_of_n(n: int):
    """
    Head (non-tail) recursion -> addition n + (...) happens after the
    recursive call returns, i.e. during backtracking
    Time Complexity -> O(n)
    Space Complexity -> O(n) (call stack)

    :param n:
    :return:
    """
    if n == 1:
        return 1

    return n + sum_of_n(n - 1)


## parameterized recursion
def sum_of_one_to_n(_sum: int, i: int, n: int):
    """
    Tail recursion -> running sum is carried forward in _sum (accumulator),
    recursive call is the LAST operation, nothing left to do on backtracking
    Time Complexity -> O(n)
    Space Complexity -> O(n) (call stack; Python has no tail-call optimization)

    :param _sum: running total so far (start with 0)
    :param i: current number (start with 1)
    :param n: upper limit
    :return: None (prints the final sum)
    """
    if i > n:
        print("sum of 1 to n -> ", _sum)
        return

    sum_of_one_to_n(_sum + i, i + 1, n)


## functional recursion
def reverse_array(l: int, r: int, nums: List[int]):
    if r >= len(nums):
        print("your r value is greater than length of array")
        return

    if l > r:
        print(nums)
        return

    nums[l], nums[r] = nums[r], nums[l]
    reverse_array(l + 1, r - 1, nums)


def check_string_palindrome(l: int, r: int, word: str):
    if l < 0 or r >= len(word):
        print("Index out of bounds")
        return None

    if l >= r:
        return True

    if word[l] != word[r]:
        return False

    return check_string_palindrome(l + 1, r - 1, word)


def check_string_iterative(word: str):
    l = 0
    r = len(word) - 1

    while l <= r:
        if word[l] != word[r]:
            return False
        l += 1
        r -= 1
    else:
        return True


def fibonacci(n: int) -> int:
    """
    Time Complexity -> O(2^n)
    Space Complexity -> O(2^n)
    """
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    print_n_numbers_reverse(5)
    print()
    print_n_numbers(5)

    print("factorial of n -> ", factorial_of_n(5))
    print("sum of n ->", sum_of_n(5))
    sum_of_one_to_n(0, 1, 5)

    reverse_array(1, 3, [1, 2, 3, 4, 5])

    is_palindrome = check_string_palindrome(0, 5, "aaebaa")
    print(is_palindrome)

    is_palindrome_itr = check_string_iterative("aabbaa")
    print(is_palindrome_itr)

    print("fibonacci num -> ", fibonacci(10))
