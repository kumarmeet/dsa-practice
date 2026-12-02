from typing import List


def selection_sort(nums: List[int]):
    """
    Time Complexity -> O(n^2)
    Space Complexity -> O(1)
    """
    n = len(nums)

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_index]:
                min_index = j

        nums[i], nums[min_index] = nums[min_index], nums[i]


    return nums


def bubble_sort(nums: List[int]):
    """
    Time Complexity -> O(n^2)
    Space Complexity -> O(1)

    Best case (if array is already sorted)
    Time Complexity -> O(n)
    Space Complexity -> O(1)
    """
    n = len(nums)

    # for i in range(n - 2, -1, -1):
    for i in range(n):
        is_swapped = False

        # for j in range(0, i + 1):
        for j in range(n - i - 1):
            if nums[j + 1] < nums[j]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                is_swapped = True

        if not is_swapped:
            ## if already sorted array
            break

    return nums


def recursion_bubble_sort(nums: List[int], i: int = 0, n=None):
    # Initialize n with the length of the array
    if n is None:
        n = len(nums)

    # Base condition: Array is completely sorted
    if n <= 1:
        return nums

    # Current pass completed, start the next pass
    # Reduce n because the largest element is already at the end
    if i == n - 1:
        return recursion_bubble_sort(nums, 0, n - 1)

    # Compare adjacent elements and swap if they are in the wrong order
    if nums[i] > nums[i + 1]:
        nums[i], nums[i + 1] = nums[i + 1], nums[i]

    # Move to the next adjacent pair
    return recursion_bubble_sort(nums, i + 1, n)


def insertion_sort(nums: List[int]):
    """
    Time Complexity -> O(n^2)
    Space Complexity -> O(1)
    """
    n = len(nums)

    for i in range(1, n):
        key = nums[i]
        j = i - 1

        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1

        nums[j + 1] = key


def recursive_insertion_sort(nums: list[int], n: int | None = None) -> None:
    if n is None:
        n = len(nums)

    # Base case: an array of size 0 or 1 is already sorted
    if n <= 1:
        return

    # 1. Recursively sort the first n - 1 elements
    recursive_insertion_sort(nums, n - 1)

    # 2. Insert the nth element (index n - 1) into the sorted subarray
    last = nums[n - 1]
    j = n - 2

    while j >= 0 and nums[j] > last:
        nums[j + 1] = nums[j]
        j -= 1

    nums[j + 1] = last


if __name__ == "__main__":
    print(selection_sort([4, 1, 7, 2]))
    print(selection_sort([5, 3, 7, 1, 2, 33, 87, 12, 43]))

    print(bubble_sort([4, 1, 7, 2]))

    arr = [3, 1, 9, 0]

    recursion_bubble_sort(arr)

    print(arr)

    arr = [3, 5, 1, 6, 2]
    insertion_sort(arr)
    print(arr)

    arr = [3, 5, 1]
    recursive_insertion_sort(arr, len(arr))
    print(arr)
