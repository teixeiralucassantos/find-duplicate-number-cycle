"""Finding the one duplicate number in an array of n+1 integers
drawn from 1..n (so exactly one value repeats, possibly more than
once), built from scratch via Floyd's cycle detection ("tortoise
and hare") - treating the array itself as a linked list where
index `i` points to index `nums[i]`, without modifying the array
or using any extra memory."""

from __future__ import annotations

__all__ = ["find_duplicate", "DuplicateArrayError"]


class DuplicateArrayError(ValueError):
    pass


def find_duplicate(nums: list[int]) -> int:
    """Returns the one value that appears more than once in
    `nums`, where `nums` has length n+1 and every element is in
    the range 1..n.

    Reinterpreting `nums` as a linked list - the "node" at index
    `i` points to the "node" at index `nums[i]` - turns this into
    cycle detection: because two or more indices map to the
    duplicated value, that value's index has two incoming pointers,
    which is exactly what creates a cycle in this implicit list (an
    array with all-distinct values 1..n would instead form one
    long chain with no cycle, since it's effectively a permutation).

    Floyd's algorithm finds the cycle's entry point - the
    duplicated value itself - in two phases: a slow pointer
    (`tortoise`, one step at a time) and a fast pointer (`hare`,
    two steps at a time) are guaranteed to meet somewhere inside
    the cycle; then resetting one pointer to the start and
    advancing both one step at a time, they are guaranteed to meet
    again exactly at the cycle's entrance - a well-known
    consequence of the distances involved, which is what makes this
    work with O(1) extra space instead of the O(n) a hash-set-based
    "have I seen this value before" approach would need.
    """
    n = len(nums) - 1
    if n < 1 or any(not (1 <= v <= n) for v in nums):
        raise DuplicateArrayError(
            "nums must have length n+1 with every element in range 1..n"
        )

    tortoise = hare = nums[0]
    while True:
        tortoise = nums[tortoise]
        hare = nums[nums[hare]]
        if tortoise == hare:
            break

    tortoise = nums[0]
    while tortoise != hare:
        tortoise = nums[tortoise]
        hare = nums[hare]

    return hare
