"""
Finding square roots with binary search.

INTEGER SQUARE ROOT PROBLEM
---------------------------
Given a non-negative integer x, return floor(sqrt(x)) without using a
built-in exponent function or operator.

Examples:
    x = 4 -> 2 because 2 * 2 = 4
    x = 8 -> 2 because sqrt(8) is approximately 2.828, which rounds down to 2

The answer is the largest integer n for which n * n <= x. For x = 8:

    n:          0     1     2     3      4
    n * n:      0     1     4     9     16
    n * n <= 8: True  True  True  False  False

The valid answers come first, followed by the invalid answers. Binary
search can therefore find the last True instead of checking every integer.

For x >= 2, the answer cannot be greater than x // 2, so that is a safe
initial right boundary. Each iteration halves the remaining search range.

Time: O(log x)
Extra space: O(1)
"""


def integer_sqrt(x):
    """Return floor(sqrt(x)) for a non-negative integer x."""
    if x < 0:
        raise ValueError("Square root is not defined for negative integers")

    if x < 2:
        return x  # The square roots of 0 and 1 are 0 and 1 respectively.

    left = 1
    right = x // 2
    answer = 1

    while left <= right:
        mid = left + (right - left) // 2

        # mid <= x // mid is equivalent to mid * mid <= x because mid > 0.
        # Avoiding the multiplication also prevents overflow in languages
        # whose integers have a fixed maximum size.
        if mid <= x // mid:
            answer = mid  # mid works, but a larger integer might also work.
            left = mid + 1
        else:
            right = mid - 1  # mid is too large, so discard everything right of it.

    return answer


def find_sqrt_with_binary_search(num):
    """
    Return the exact integer square root of num, or -1 if none exists.

    Unlike integer_sqrt, this function does not round down. For example,
    it returns 4 for 16 and -1 for 8. num must be a non-negative integer.

    Time: O(log num)
    Extra space: O(1)
    """
    if num < 0:
        return -1

    if num < 2:
        return num

    i = 1
    j = num // 2

    while i <= j:
        mid = i + (j - i) // 2

        if mid * mid == num:
            return mid
        elif mid * mid < num:
            i = mid + 1  # mid is too small, so only larger values can work.
        else:
            j = mid - 1  # mid is too large, so only smaller values can work.

    return -1


def find_sqrt_with_precision(x, precision=1e-9):
    """
    Approximate the real square root of x using binary search.

    The result differs from the real square root by at most precision.
    A smaller precision gives a more accurate result but requires more
    iterations. x must be non-negative and precision must be positive.

    Unlike integer_sqrt, this function also supports numbers between 0 and 1.
    For example, sqrt(0.25) is 0.5, which is greater than the input.

    Time: O(log((max(x, 1)) / precision))
    Extra space: O(1)
    """
    if x < 0:
        return None  # Real square roots are not defined for negative numbers.

    if precision <= 0:
        raise ValueError("precision must be greater than zero")

    # For x >= 1, sqrt(x) <= x. For 0 <= x < 1, sqrt(x) <= 1.
    low = 0.0
    high = float(x) if x >= 1 else 1.0

    # Keep halving the interval until its width is at most precision.
    # The real square root remains between low and high throughout.
    while high - low > precision:
        mid = (low + high) / 2

        if mid * mid < x:
            low = mid  # mid is too small, so the answer is above it.
        else:
            high = mid  # mid is either the answer or larger than it.

    return (low + high) / 2


if __name__ == "__main__":
    # Examples of the three different return behaviors.
    print(integer_sqrt(8))                 # 2: rounded-down square root
    print(find_sqrt_with_binary_search(8)) # -1: 8 is not a perfect square
    print(find_sqrt_with_precision(16))    # Approximately 4.0
