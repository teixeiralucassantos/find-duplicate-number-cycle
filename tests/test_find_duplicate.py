import random

import pytest

from find_duplicate_number_cycle import DuplicateArrayError, find_duplicate


class TestKnownExamples:
    def test_a_simple_example(self):
        assert find_duplicate([1, 3, 4, 2, 2]) == 2

    def test_the_duplicate_appears_early(self):
        assert find_duplicate([3, 1, 3, 4, 2]) == 3

    def test_the_smallest_possible_array(self):
        assert find_duplicate([1, 1]) == 1

    def test_the_same_value_repeated_many_times(self):
        assert find_duplicate([2, 2, 2, 2, 2]) == 2


class TestValidation:
    def test_a_value_out_of_the_valid_range_is_rejected(self):
        with pytest.raises(DuplicateArrayError):
            find_duplicate([1, 2, 3])

    def test_too_short_an_array_is_rejected(self):
        with pytest.raises(DuplicateArrayError):
            find_duplicate([1])


class TestRandomStressWithConstructedInputs:
    def test_many_random_constructed_arrays_find_the_correct_duplicate(self):
        """The core correctness property: given an array built
        from the numbers 1..n plus one extra duplicate (shuffled),
        Floyd's cycle detection must always recover the exact
        duplicated value - confirming the "array as implicit
        linked list" reinterpretation correctly identifies the
        cycle's entry point regardless of where the duplicate's
        two copies land after shuffling."""
        rng = random.Random(1)
        for _ in range(200):
            n = rng.randint(1, 15)
            duplicate = rng.randint(1, n)
            nums = list(range(1, n + 1)) + [duplicate]
            rng.shuffle(nums)
            assert find_duplicate(nums) == duplicate

    def test_the_array_is_never_mutated(self):
        nums = [1, 3, 4, 2, 2]
        original = list(nums)
        find_duplicate(nums)
        assert nums == original
