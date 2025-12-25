from time import perf_counter

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int, coins=COINS) -> dict[int, int]:
    """
    Жадібний алгоритм: беремо найбільші монети першими.
    Повертає словник {номінал: кількість}.
    """
    if amount < 0:
        raise ValueError("amount must be >= 0")

    result: dict[int, int] = {}
    remaining = amount

    for coin in sorted(coins, reverse=True):
        if remaining == 0:
            break
        cnt = remaining // coin
        if cnt:
            result[coin] = cnt
            remaining -= coin * cnt

    return result


def find_min_coins(amount: int, coins=COINS) -> dict[int, int]:
    """
    Динамічне програмування (мінімальна кількість монет).
    dp[x] = мін. кількість монет для суми x
    parent[x] = монета, яку взяли останньою для отримання dp[x]
    """
    if amount < 0:
        raise ValueError("amount must be >= 0")
    if amount == 0:
        return {}

    coins = sorted(coins)  # для стабільного відновлення рішення
    INF = amount + 1

    dp = [INF] * (amount + 1)
    parent = [-1] * (amount + 1)
    dp[0] = 0

    for s in range(1, amount + 1):
        best_coin = -1
        best = INF
        for c in coins:
            if c > s:
                break
            if dp[s - c] + 1 < best:
                best = dp[s - c] + 1
                best_coin = c
        dp[s] = best
        parent[s] = best_coin

    if dp[amount] >= INF:
        return {}  # якщо раптом неможливо (для наших монет з 1 — завжди можливо)

    # Відновлення відповіді
    res: dict[int, int] = {}
    cur = amount
    while cur > 0:
        c = parent[cur]
        if c == -1:
            break
        res[c] = res.get(c, 0) + 1
        cur -= c

    return res


def _benchmark(amounts: list[int], repeats: int = 2000) -> None:
    print("Benchmark (time in seconds):")
    for a in amounts:
        t0 = perf_counter()
        for _ in range(repeats):
            find_coins_greedy(a)
        t1 = perf_counter()

        t2 = perf_counter()
        for _ in range(repeats):
            find_min_coins(a)
        t3 = perf_counter()

        print(
            f"amount={a:<8} greedy={t1 - t0:.6f}   dp={t3 - t2:.6f}"
        )


if __name__ == "__main__":
    amount = 113
    print("Greedy:", find_coins_greedy(amount))
    print("DP:    ", find_min_coins(amount))

    # приклад порівняння на більших сумах
    _benchmark([113, 1000, 10_000, 50_000], repeats=300)
