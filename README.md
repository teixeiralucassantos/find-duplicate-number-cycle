# find-duplicate-number-cycle

Finding the one duplicate number in an array of n+1 integers drawn
from 1..n, built entirely from scratch via Floyd's cycle detection
("tortoise and hare") - O(n) time, O(1) extra space, and the
original array is never modified.

## Decisions worth knowing

- **The array is reinterpreted as a linked list**: the "node" at
  index `i` "points to" the node at index `nums[i]`. Because two or
  more indices map to the duplicated value, that value's position
  has two incoming pointers - exactly what creates a cycle in this
  implicit list. An array with all-distinct values 1..n would
  instead be a permutation, forming one long chain with no cycle
  at all.
- **Floyd's algorithm finds the cycle's entry point - the
  duplicated value itself - in two phases**: first a slow pointer
  and a fast pointer (moving one and two steps at a time) meet
  somewhere inside the cycle; then resetting one pointer to the
  start and advancing both one step at a time, they meet again
  exactly at the cycle's entrance. This is a well-known consequence
  of the distances involved in a cycle detection problem, not
  specific to this particular array-as-list framing.
- **This finds the duplicate with O(1) extra space**, unlike a
  hash-set-based "have I seen this value before" approach, which
  would need O(n) extra space to track every value seen so far.

## Usage

```python
from find_duplicate_number_cycle import find_duplicate

find_duplicate([1, 3, 4, 2, 2])  # 2
find_duplicate([3, 1, 3, 4, 2])  # 3
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a raffle-ticket
duplicate-detection scenario, the classic textbook examples, a
value repeated more than twice, validation, and 200 random
constructed arrays (the numbers 1..n plus one extra duplicate,
shuffled) confirming the correct value is always recovered.

- `test_many_random_constructed_arrays_find_the_correct_duplicate`
  is the strongest available correctness check - confirming the
  cycle-detection approach correctly identifies the duplicate
  regardless of where its two copies land after shuffling.
- `test_the_array_is_never_mutated` confirms the implementation
  only *reads* the array as an implicit list, never writes to it.

## Known limitations

- This requires the specific invariant that `nums` has length n+1
  with every value in 1..n and exactly one value repeated
  (possibly more than twice); `DuplicateArrayError` is raised for
  a value outside that range or an array too short to satisfy it,
  but a malformed array that happens to pass those checks (e.g.
  two different values each duplicated) is outside what this
  problem is defined for.
