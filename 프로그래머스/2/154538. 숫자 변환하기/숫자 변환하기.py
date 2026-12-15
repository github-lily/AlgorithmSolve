def solution(x, y, n):
    dp = [float('inf')] * (y + 1)
    dp[x] = 0

    for i in range(x, y + 1):
        if dp[i] == float('inf'):
            continue

        for nxt in (i + n, i * 2, i * 3):
            if nxt <= y:
                dp[nxt] = min(dp[nxt], dp[i] + 1)

    if dp[y] == float('inf'):
        return -1

    return dp[y]