from typing import List


def hash_list(n: List[int], m: List[int]):
    """
    constraints
    1 <= n[i] <= 10
    n can have 10^8 elements
    m can have 10^8 elements

    Time Complexity: O(n + m)
    Space Complexity: O(1)

    """
    list_hash = [0] * 11

    for num in n:
        list_hash[num] += 1

    for num in m:
        if num < 1 or num > 10:
            print(f"m[i] {num} -> ", 0)
        else:
            print(f"m[i] {num} -> ", list_hash[num])

    return list_hash


def hash_dict(n: List[int], m: List[int]):
    """
    constraints
    a <= n[i] <= z

    Time Complexity: O(n + m)
    Space Complexity: O(1)

    """
    hash_num_dict = {}

    for num in n:
        hash_num_dict[num] = hash_num_dict.get(num, 0) + 1

    for i in m:
        print(f"m[i] {i} -> ", hash_num_dict.get(i, 0))

    return hash_num_dict


def char_hash_list(n: str, m: List[str]):
    """
    constraints
    a <= n[i] <= z

    Time Complexity: O(n + m)
    Space Complexity: O(1)

    """
    char_hash = [0] * 26

    for char in n:
        ascii_value = ord(char)
        index = ascii_value - 97
        char_hash[index] += 1

    for ch in m:
        ascii_value = ord(ch)
        index = ascii_value - 97
        print(f"m[i] {ch} -> ", char_hash[index])

    return char_hash


def hash_char_dict(n: str, m: List[str]):
    """
    constraints
    a <= n[i] <= z

    Time Complexity: O(n + m)
    Space Complexity: O(1)

    """
    char_hash__dict = {}

    for num in n:
        char_hash__dict[num] = char_hash__dict.get(num, 0) + 1

    for i in m:
        print(f"m[i] {i} -> ", char_hash__dict.get(i, 0))

    return char_hash__dict


if __name__ == "__main__":
    sol = hash_list([5, 3, 2, 2, 1, 5, 5, 7, 5, 10], [10, 111, 19, 5, 67, 2])
    print(sol)

    char_sol = char_hash_list("azyxyyzaaaa", ["d", "a", "a", "y", "z"])
    print(char_sol)

    sol_dict = hash_dict([5, 3, 2, 2, 1, 5, 5, 7, 5, 10], [10, 111, 19, 5, 67, 2])
    print(sol_dict)

    char_dict_sol = hash_char_dict("azyxyyzaaaa", ["d", "a", "a", "y", "z"])
    print(char_dict_sol)
