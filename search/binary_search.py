'''
Resources
More abstract template for binary search: https://leetcode.com/problems/koko-eating-bananas/solutions/769702/python-clear-explanation-powerful-ultimate-binary-search-template-solved-many-problems
'''

def binary_search(nums, target):
    """
    Return an index containing target, or -1 if target is absent.

    nums must be sorted in ascending order. If the target appears more
    than once, this function may return any of its positions.

    The answer, if present, is always between i and j inclusive.
    Comparing the middle value with target lets us discard the half
    that cannot contain it.

    Time: O(log n)
    Extra space: O(1)
    """
    i = 0
    j = len(nums) - 1
    while i <= j:
        mid = i + (j - i) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] > target:
            j = mid - 1
        else:
            i = mid + 1
    
    return -1


def search_in_rotated_array(nums, target):
    """
    Return an index containing target, or -1 if target is absent.

    nums must be an ascending array with distinct values that may have
    been rotated. For example, [0, 1, 2, 4, 5, 6] could become
    [4, 5, 6, 0, 1, 2].

    At each step, at least one side of mid is sorted:
    1. Determine which side is sorted.
    2. Check whether target lies within that side's value range.
    3. Keep that side if it does; otherwise, search the other side.

    This version is not reliable when nums contains duplicates.

    Time: O(log n)
    Extra space: O(1)
    """
    i = 0
    j = len(nums) - 1
    while i <= j:
        mid = i + (j - i) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] >= nums[i]:
            if target >= nums[i] and target <= nums[mid]:
                j = mid - 1
            else:
                i = mid+1
        else:
            if target <= nums[j] and target >= nums[mid]:
                i = mid+1
            else:
                j = mid - 1

    return -1


def search_in_rotated_array_dup(nums, target):
    """
    Return an index containing target, or -1 if target is absent.

    nums is a rotated, non-decreasing array and may contain duplicates.
    The returned index is not necessarily the first or last occurrence.

    Usually, we search the sorted side when target falls within its
    value range. However, when nums[i] == nums[mid] == nums[j], we
    cannot determine which side is sorted.

    In that case, discard one element from each end. This is safe here
    because nums[mid] was already checked and was not the target, so
    the equal endpoint values cannot be the target either.

    Removing duplicates one at a time can make the worst-case time O(n).
    Extra space: O(1)
    """
    i = 0
    j = len(nums) - 1
    result = -1
    while i <= j:
        mid = i + (j - i) // 2
        if nums[mid] == target:
            result = mid
            j = mid - 1
        elif nums[i] == nums[mid] == nums[j]:
            i += 1
            j -= 1
        elif nums[mid] >= nums[i]:
            if target >= nums[i] and target <= nums[mid]:
                j = mid - 1
            else:
                i = mid+1
        else:
            if target <= nums[j] and target >= nums[mid]:
                i = mid+1
            else:
                j = mid - 1

    return result


def binary_search_condition(nums):
    """
    Return the first index for which condition(value) is True.

    The condition results must have this form:

        False, False, ..., False, True, True, ..., True

    If the condition is False for every element, return len(nums).

    When condition(nums[mid]) is True, mid could be the answer, so keep
    it by setting right = mid. When it is False, mid cannot be the
    answer, so discard it by setting left = mid + 1.

    Time: O(log n)
    Extra space: O(1)
    """

    def condition(val):
        # Replace this placeholder with the condition for your problem.
        pass

    left = 0
    right = len(nums) - 1
    while left < right:
        mid = left + (right - left) // 2
        if condition(nums[mid]):
            right = mid
        else:
            left = mid + 1
    return left


def binary_search_with_bounds(nums):
    """
    Return the smallest value in a rotated, non-decreasing array.

    Examples:
        [4, 5, 6, 0, 1, 2] -> 0
        [1, 2, 3, 4]       -> 1

    Compare the middle value with the rightmost value:
    - If nums[mid] > nums[right], the minimum is to the right of mid.
    - Otherwise, the minimum is at mid or somewhere to its left, so
      mid must remain inside the search range.

    Despite the current function name, this does not calculate a lower
    or upper bound. nums must not be empty.

    Time: O(log n)
    Extra space: O(1)
    """
    left = 0
    right = len(nums) - 1
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] > nums[right]:        
            left = mid+1
        else:
            right = mid
    return nums[left]