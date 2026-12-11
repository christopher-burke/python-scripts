#!/usr/bin/env python3

"""Two Sums.

Given an array of integers, return indices of the two
numbers such that they add up to a specific target.

You may assume that each input would have exactly
one solution, and you may not use the same element twice.

https://leetcode.com/problems/two-sum/description/
"""


def two_sums_brute_force(nums: list, target: int, *args, **kwargs):
    """Return the two indices in nums that add up to target.

    This is a Brute force method.
    """
    for i, val_i in enumerate(nums):
        for j in range(i + 1, len(nums)):
            if val_i + nums[j] == target:
                return f"[{i}, {j}]"
    return "No two sum solution"


def two_sums(nums: list, target: int, *args, **kwargs):
    """Return the two indices in nums that add up to target.

    This uses python dictionaries.
    """
    seen: dict[int, int] = {}

    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return f"[{seen[complement]}, {index}]"
        seen[num] = index

    return "No two sum solution"


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9
    print(two_sums_brute_force(**locals()))
    print(two_sums(**locals()))
