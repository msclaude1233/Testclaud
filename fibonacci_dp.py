def fibonacci_memoization(n, memo=None):
    """
    Find the n-th Fibonacci number using memoization (top-down DP).
    Time: O(n), Space: O(n)
    """
    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n <= 1:
        return n

    memo[n] = fibonacci_memoization(n - 1, memo) + fibonacci_memoization(n - 2, memo)
    return memo[n]


def fibonacci_tabulation(n):
    """
    Find the n-th Fibonacci number using tabulation (bottom-up DP).
    Time: O(n), Space: O(n)
    """
    if n <= 1:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def fibonacci_space_optimized(n):
    """
    Find the n-th Fibonacci number using space-optimized DP.
    Time: O(n), Space: O(1)
    """
    if n <= 1:
        return n

    prev2, prev1 = 0, 1

    for _ in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current

    return prev1


def fibonacci_matrix_exponentiation(n):
    """
    Find the n-th Fibonacci number using matrix exponentiation.
    Time: O(log n), Space: O(log n)
    """
    if n <= 1:
        return n

    def matrix_multiply(a, b):
        return [
            [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]]
        ]

    def matrix_power(matrix, power):
        if power == 1:
            return matrix

        if power % 2 == 0:
            half = matrix_power(matrix, power // 2)
            return matrix_multiply(half, half)
        else:
            return matrix_multiply(matrix, matrix_power(matrix, power - 1))

    base_matrix = [[1, 1], [1, 0]]
    result = matrix_power(base_matrix, n)
    return result[0][1]


if __name__ == "__main__":
    n = 10

    print(f"Finding the {n}-th Fibonacci number using different DP approaches:\n")

    print(f"Memoization:            {fibonacci_memoization(n)}")
    print(f"Tabulation:             {fibonacci_tabulation(n)}")
    print(f"Space-Optimized:        {fibonacci_space_optimized(n)}")
    print(f"Matrix Exponentiation:  {fibonacci_matrix_exponentiation(n)}")

    print("\n--- Performance Comparison ---")
    import time

    n = 35

    start = time.time()
    result = fibonacci_memoization(n)
    memo_time = time.time() - start
    print(f"Memoization (n={n}): {result} - Time: {memo_time:.6f}s")

    start = time.time()
    result = fibonacci_tabulation(n)
    tab_time = time.time() - start
    print(f"Tabulation (n={n}): {result} - Time: {tab_time:.6f}s")

    start = time.time()
    result = fibonacci_space_optimized(n)
    opt_time = time.time() - start
    print(f"Space-Optimized (n={n}): {result} - Time: {opt_time:.6f}s")

    start = time.time()
    result = fibonacci_matrix_exponentiation(n)
    matrix_time = time.time() - start
    print(f"Matrix Exponentiation (n={n}): {result} - Time: {matrix_time:.6f}s")
