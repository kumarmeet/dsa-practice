import json
from collections import Counter
from typing import List


def count_frequency(nums: List[int]):
    """
        Time Complexity: O(n)
        Space Complexity: O(1)
    """
    frequency = dict()

    for i in range(0, len(nums)):
        if nums[i] in frequency:
            frequency[nums[i]] += 1
        else:
            frequency[nums[i]] = 1

    print(json.dumps(frequency, indent=4))


def count_frequency_using_count_method(nums: List[int]):
    """
        Time Complexity: O(n²)
        Space Complexity: O(1)
    """
    frequency = dict()

    for i in range(0, len(nums)):
        frequency[nums[i]] = nums.count(nums[i])

    print(json.dumps(frequency, indent=4))


def count_frequency_using_get_method(nums: List[int]):
    """
        Time Complexity: O(n)
        Space Complexity: O(1)
    """
    hash_map = dict()

    for i in range(0, len(nums)):
        hash_map[nums[i]] = hash_map.get(nums[i], 0) + 1


    print(json.dumps(hash_map, indent=4))


def count_frequency_using_counter_class(nums: List[int]):
    """
        Time Complexity: O(n)
        Space Complexity: O(1)
    """
    hash_map = dict(Counter(nums))
    print(json.dumps(hash_map, indent=4))


def find_frequency(arr: List[int], x: int):
    """
        Time Complexity: O(n)
        Space Complexity: O(1)
    """
    hash_map = dict()

    for i in range(0, len(arr)):
        hash_map[arr[i]] = hash_map.get(arr[i], 0) + 1

    return hash_map.get(x, 0)


def frequency_limited_array(arr: List[int]):
    hash_map = dict()
    max_num_in_list = len(arr)
    res = [0] * max_num_in_list

    for i in range(0, len(arr)):
        hash_map[arr[i]] = hash_map.get(arr[i], 0) + 1

    for k, v in hash_map.items():
        res[int(k) - 1] = v

    return res


if __name__ == "__main__":
    count_frequency([5, 6, 7, 7, 1, 9, 111, 1, 1, 5, 1, 1])
    count_frequency_using_count_method([33, 5, 4, 7, 123, 4, 5, 0, 1, 2, 33, 4])
    count_frequency_using_get_method([1, 2, 1, 3, 2, 1])
    count_frequency_using_counter_class([1, 4, 5, 2, 1, 4, 8, 9, 2, 3, 4, 1, 5, 9])


    print(find_frequency([1, 4, 5, 2, 1, 4, 8, 9, 2, 3, 4, 1, 5, 9], 9))

    print(frequency_limited_array([2, 1, 1]))
