"""Original Ascend exercises for choice search, state transitions and scheduling."""

from bisect import bisect_left
from collections import Counter, deque
from functools import lru_cache
from heapq import heappush, heappop
from itertools import combinations, permutations, product
from math import comb, prod
from .base import exercise


def _text(r, size, alphabet="abc"):
    return "".join(r.choices(alphabet, k=size))


def _numbers(r, big, limit, low=0, high=30, minimum=1, small=8):
    size = limit if big else r.randint(minimum, small)
    return (r.choices(range(low, high + 1), k=size),)


def _distinct(r, big):
    return (r.sample(range(-10, 11), 10 if big else r.randint(1, 6)),)


def _parts(nums):
    for k in range(len(nums) + 1):
        yield from combinations(nums, k)


def _unordered(args, got, expected):
    # Keep multiplicities: emitting the same valid answer twice must fail.
    return isinstance(got, list) and sorted(got) == sorted(expected)


def _combinations(args, got, expected):
    return (isinstance(got, list) and
            all(isinstance(row, list) and all(type(i) is int for i in row) for row in got)
            and sorted(map(sorted, got)) == sorted(map(sorted, expected)))


@exercise(63, "Given 1–10 distinct integers from -10 to 10, return every subset, including the empty one, once. Both levels may be in any order.",
          "What two choices are available for each element?",
          [([4, -2],)], _distinct, lambda nums: list(map(list, _parts(nums))),
          edges=[([0],)], check=_combinations)
def subsets(nums):
    out = [[]]
    for x in nums:
        out += [row + [x] for row in out]
    return out


def _repeat_combos(nums, target):
    rows = []
    for counts in product(*(range(target // x + 1) for x in nums)):
        if sum(x * n for x, n in zip(nums, counts)) == target:
            rows.append([x for x, n in zip(nums, counts) for _ in range(n)])
    return rows


@exercise(64, "Choose from 1–30 distinct candidate values in 2–40. Each can be used repeatedly. Return each different multiset adding to target (1–40) once, in any order.",
          "Which candidate index can the next choice start from if repeats are allowed?",
          [([2, 4, 5], 8)], lambda r, b: (r.sample(range(2, 41), 24), 40) if b else
          (r.sample(range(2, 11), r.randint(1, 5)), r.randint(1, 12)),
          _repeat_combos, edges=[([6], 5), ([3], 9)], check=_combinations)
def combinationSum(candidates, target):
    out = []
    values = sorted(candidates)

    def visit(start, remaining, path):
        if not remaining:
            out.append(path)
            return
        for i in range(start, len(values)):
            if values[i] > remaining:
                break
            visit(i, remaining - values[i], path + [values[i]])

    visit(0, target, [])
    return out


@exercise(65, "From 1–100 candidates valued 1–50, return all unique multisets totaling target (1–30). Each index can be taken once. Repeated values are allowed. Order is irrelevant.",
          "When should identical candidates be skipped at the same decision depth?",
          [([4, 2, 4, 1, 3], 6)],
          lambda r, b: (r.choices(range(1, 12), k=100 if b else r.randint(1, 9)), 30 if b else r.randint(1, 15)),
          lambda nums, t: [list(p) for p in set(_parts(sorted(nums))) if sum(p) == t],
          edges=[([2, 2, 2], 4), ([2], 4)], check=_combinations)
def combinationSum2(candidates, target):
    values = sorted(candidates)
    out = []

    def visit(start, left, path):
        if left == 0:
            out.append(path)
            return
        for i in range(start, len(values)):
            if values[i] > left:
                break
            if i == start or values[i] != values[i - 1]:
                visit(i + 1, left - values[i], path + [values[i]])

    visit(0, target, [])
    return out


@exercise(66, "Arrange 1–6 distinct integers between -10 and 10 in every possible order. Return the list of arrangements without repeats. The outer order is arbitrary.",
          "After selecting the first element, what remains available?",
          [([7, 3, -1],)], lambda r, b: (r.sample(range(-10, 11), 6),) if b else _distinct(r, b),
          lambda a: [list(p) for p in permutations(a)], edges=[([5],)], check=_unordered)
def permute(nums):
    out = []

    def visit(path, rest):
        if not rest:
            out.append(path)
        for i, x in enumerate(rest):
            visit(path + [x], rest[:i] + rest[i + 1:])

    visit([], nums)
    return out


@exercise(67, "Return every distinct subset of 1–10 integers (-10 to 10), including the empty subset. Equal occurrences are indistinguishable, but you may use as many as appear. Order is arbitrary.",
          "For each distinct value, how many copies can a subset take?",
          [([2, 5, 2],)], lambda r, b: _numbers(r, b, 10, -3, 3),
          lambda a: [list(p) for p in set(_parts(sorted(a)))],
          edges=[([1, 1, 1],)], check=_combinations)
def subsetsWithDup(nums):
    out = [[]]
    for x, n in Counter(nums).items():
        out = [row + [x] * k for row in out for k in range(n + 1)]
    return out


def _balanced(s):
    depth = 0
    for ch in s:
        depth += 1 if ch == "(" else -1
        if depth < 0:
            return False
    return depth == 0


@exercise(68, "List each well-formed string containing n pairs of parentheses once, in any order. Each closing parenthesis must match an earlier unused opening one. 1 ≤ n ≤ 8.",
          "When is appending a closing parenthesis safe?",
          [(3,)], lambda r, b: (r.randint(7, 8) if b else r.randint(1, 5),),
          lambda n: ["".join(p) for p in product("()", repeat=2*n) if _balanced(p)],
          edges=[(1,)], check=_unordered)
def generateParenthesis(n):
    out = []

    def visit(s, opened, closed):
        if closed == n:
            out.append(s)
        if opened < n:
            visit(s + "(", opened + 1, closed)
        if closed < opened:
            visit(s + ")", opened, closed + 1)

    visit("", 0, 0)
    return out


def _word_board(r, big):
    m, n = (6, 6) if big else (r.randint(1, 3), r.randint(1, 4))
    return [list(_text(r, n)) for _ in range(m)], _text(r, 13 if big else r.randint(1, 6))


def _walks(board, word):
    paths = {((i, j),) for i, row in enumerate(board) for j, x in enumerate(row) if x == word[0]}
    for ch in word[1:]:
        paths = {path + ((i, j),) for path in paths for i, row in enumerate(board)
                 for j, x in enumerate(row) if x == ch and (i, j) not in path
                 and abs(path[-1][0] - i) + abs(path[-1][1] - j) == 1}
    return bool(paths)


@exercise(69, "A rectangular board has 1–6 rows and columns of letters. Can you spell word (1–15 letters) along a path of horizontally or vertically neighboring cells, without revisiting any cell? Match case exactly.",
          "Which cells should become available again after a failed path?",
          [([['m', 'i'], ['k', 'l']], 'milk')], _word_board, _walks,
          edges=[([['a', 'b']], 'aba'), ([['a', 'b'], ['c', 'd']], 'ad')])
def exist(board, word):
    m, n = len(board), len(board[0])
    used = set()

    def search(i, j, k):
        if not (0 <= i < m and 0 <= j < n) or (i, j) in used or board[i][j] != word[k]:
            return False
        if k == len(word) - 1:
            return True
        used.add((i, j))
        ok = any(search(i + dx, j + dy, k + 1) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        used.remove((i, j))
        return ok

    return any(search(i, j, 0) for i in range(m) for j in range(n))


def _cuts(s):
    for bits in range(1 << (len(s) - 1)):
        points = [0] + [i for i in range(1, len(s)) if bits >> (i-1) & 1] + [len(s)]
        row = [s[i:j] for i, j in zip(points, points[1:])]
        if all(x == x[::-1] for x in row):
            yield row


@exercise(70, "Split s (1–16 lowercase letters) into nonempty consecutive palindromes. Return all such partitions in any order. Within each partition keep the original left-to-right order.",
          "Which prefixes can serve as the first piece?",
          [('evee',)], lambda r, b: (_text(r, 16 if b else r.randint(1, 8)),),
          lambda s: list(_cuts(s)), edges=[('a',), ('aaaa',)], check=_unordered)
def partition(s):
    out = []

    def visit(i, path):
        if i == len(s):
            out.append(path)
        for j in range(i+1, len(s)+1):
            part = s[i:j]
            if part == part[::-1]:
                visit(j, path + [part])

    visit(0, [])
    return out


_KEYS = dict(zip("23456789", "abc def ghi jkl mno pqrs tuv wxyz".split()))


@exercise(71, "For 0–4 phone digits (2 through 9), choose one letter per digit in order. The groups are abc, def, ghi, jkl, mno, pqrs, tuv, wxyz respectively. Return all possible strings in any order, or [] for no digits.",
          "How can a new digit extend each prefix you already have?",
          [('47',)], lambda r, b: (_text(r, 4 if b else r.randint(0, 3), '23456789'),),
          lambda s: [''.join(p) for p in product(*map(_KEYS.get, s))] if s else [],
          edges=[('',), ('99',)], check=_unordered)
def letterCombinations(digits):
    groups = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
    out = [""] if digits else []
    for digit in digits:
        out = [s + ch for s in out for ch in groups[int(digit)-2]]
    return out


def _queen_boards(n):
    return [["."*c + "Q" + "."*(n-c-1) for c in cols]
            for cols in permutations(range(n))
            if all(abs(cols[i] - cols[j]) != j - i for i, j in combinations(range(n), 2))]


@exercise(72, "Place n queens on an n by n chessboard so that no row, column or diagonal has two queens. Return all valid boards in any order, each a list of n strings using Q for a queen and . for empty. 1 ≤ n ≤ 9.",
          "Which two expressions identify the diagonals crossing a square?",
          [(4,)], lambda r, b: (r.randint(8, 9) if b else r.randint(1, 6),),
          _queen_boards, edges=[(1,), (2,), (3,)], check=_unordered)
def solveNQueens(n):
    out = []

    def place(board, columns, up, down):
        row = len(board)
        if row == n:
            out.append(board)
        for col in range(n):
            if col not in columns and row+col not in up and row-col not in down:
                line = "."*col + "Q" + "."*(n-1-col)
                place(board + [line], columns | {col}, up | {row+col}, down | {row-col})

    place([], set(), set(), set())
    return out


# Dynamic programming

@exercise(99, "Start on level 0. Each move rises by one or two levels. How many ordered move sequences finish exactly at level n (1–45)?",
          "Which two levels can immediately precede n?",
          [(5,)], lambda r, b: (r.randint(40, 45) if b else r.randint(1, 16),),
          lambda n: sum(comb(n-k, k) for k in range(n//2+1)), edges=[(1,), (2,)])
def climbStairs(n):
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def _stairs(cost):
    def visit(i):
        return 0 if i >= len(cost) else cost[i] + min(visit(i+1), visit(i+2))
    return min(visit(0), visit(1))


@exercise(100, "Start at index 0 or 1. Pay cost[i] when leaving step i, then advance by one or two. Return the least total payment to reach index len(cost). There are 2–1000 steps with costs from 0 to 999.",
          "Can both starting steps be reached without paying anything?",
          [([4, 1, 6, 2],)], lambda r, b: _numbers(r, b, 1000, 0, 999, 2),
          _stairs, edges=[([0, 1],), ([10, 5],)])
def minCostClimbingStairs(cost):
    a, b = 0, 0
    for i in range(2, len(cost)+1):
        a, b = b, min(a + cost[i-2], b + cost[i-1])
    return b


def _robbery(nums, circular=False):
    n = len(nums)
    return max(sum(nums[i] for i in p) for p in _parts(range(n))
               if all(y-x > 1 for x, y in zip(p, p[1:]))
               and not (circular and n > 1 and 0 in p and n-1 in p))


@exercise(101, "Each house in a row holds nums[i] dollars. Choosing two neighboring houses triggers an alarm. Return the greatest total you can collect safely. There are 1–100 houses, each holding 0–400.",
          "If the last house is chosen, which shorter prefix is still available?",
          [([6, 9, 4, 2, 8],)], lambda r, b: _numbers(r, b, 100, 0, 400),
          _robbery, edges=[([0],), ([5, 8, 5],)])
def rob(nums):
    prev, best = 0, 0
    for x in nums:
        prev, best = best, max(best, prev + x)
    return best


@exercise(102, "Houses form a ring, so the last and first are neighbors too. Maximize the sum of selected values without selecting neighboring houses. A single house may be selected. 1–100 values in 0–1000.",
          "Which two linear cases cover every safe choice of the endpoints?",
          [([8, 1, 2, 9],)], lambda r, b: _numbers(r, b, 100, 0, 1000),
          lambda a: _robbery(a, True), edges=[([7],), ([4, 8],), ([8, 2, 8],)])
def robCircular(nums):
    def line(values):
        a, b = 0, 0
        for x in values:
            a, b = b, max(b, a + x)
        return b

    return max(nums[0], line(nums[:-1]), line(nums[1:]))


def _palindromes(s):
    for i in range(len(s)):
        for j in range(i+1, len(s)+1):
            if s[i:j] == s[i:j][::-1]:
                yield s[i:j]


def _string(r, b):
    return (_text(r, 1000 if b else r.randint(1, 10)),)


@exercise(103, "Return a longest contiguous substring of s that reads the same backward and forward. Any tie is valid. Input is 1–1000 case-sensitive letters or digits.",
          "What can lie at the center of an even-length palindrome?",
          [('levelup',)], _string, lambda s: max(_palindromes(s), key=len),
          edges=[('ab',), ('abba',), ('a',)],
          check=lambda args, got, exp: isinstance(got, str) and got in args[0] and got == got[::-1] and len(got) == len(exp))
def longestPalindrome(s):
    best = ""
    for center in range(2*len(s)-1):
        i, j = center//2, (center+1)//2
        while i >= 0 and j < len(s) and s[i] == s[j]:
            i -= 1
            j += 1
        if j-i-1 > len(best):
            best = s[i+1:j]
    return best


@exercise(104, "For s of 1–1000 lowercase letters, count all nonempty palindromic substrings. Equal substrings at different positions count separately.",
          "How many palindromes can one center contribute?",
          [('peep',)], _string, lambda s: len(list(_palindromes(s))), edges=[('aaaa',), ('a',)])
def countSubstrings(s):
    count = 0
    for center in range(2*len(s)-1):
        i, j = center//2, (center+1)//2
        while i >= 0 and j < len(s) and s[i] == s[j]:
            count += 1
            i -= 1
            j += 1
    return count


def _decode(s):
    if not s:
        return 1
    return sum(_decode(s[k:]) for k in (1, 2) if k <= len(s) and s[0] != '0' and int(s[:k]) <= 26)


@exercise(105, "Each letter A to Z is encoded as its number 1 to 26 without leading zeros. Count all messages producing digit string s of length 1–100. Return 0 if none exist.",
          "Can a zero ever form a code on its own?",
          [('1210',)], lambda r, b: (_text(r, 100 if b else r.randint(1, 10), '01122367'),),
          _decode, edges=[('06',), ('10',), ('30',), ('111111',)])
def numDecodings(s):
    a, b = 0, 1
    for i, ch in enumerate(s):
        ways = b if ch != '0' else 0
        if i and '10' <= s[i-1:i+1] <= '26':
            ways += a
        a, b = b, ways
    return b


def _coin_minimum(coins, amount):
    frontier = {0}
    for steps in range(amount+1):
        if amount in frontier:
            return steps
        frontier = {x+c for x in frontier for c in coins if x+c <= amount}
    return -1


@exercise(106, "Pay amount (0–10000) exactly using unlimited copies of 1–12 distinct denominations between 1 and 2147483647. Return the fewest coins needed, or -1 if impossible.",
          "Which reachable totals can be completed using one last coin?",
          [([3, 5, 7], 11)], lambda r, b: (r.sample(range(1, 90), 12), 10000) if b else
          (r.sample(range(1, 12), r.randint(1, 6)), r.randint(0, 20)), _coin_minimum,
          edges=[([2147483647], 0), ([2], 3), ([1, 2147483647], 2)], module='gold/knapsack')
def coinChange(coins, amount):
    dp = [0] + [amount+1] * amount
    for coin in coins:
        for i in range(coin, amount+1):
            dp[i] = min(dp[i], 1 + dp[i-coin])
    return dp[-1] if dp[-1] <= amount else -1


@exercise(107, "Find the largest product of any nonempty consecutive slice of nums. Length 1–20000, values from -10 to 10. Every slice product fits in a signed 32-bit integer.",
          "What happens to a very negative running product after multiplying by a negative value?",
          [([-2, 3, -4, 0],)], lambda r, b: (r.choices([-1, 0, 1], k=20000),) if b else
          _numbers(r, b, 20000, -6, 6), lambda a: max(prod(a[i:j]) for i in range(len(a)) for j in range(i+1, len(a)+1)),
          edges=[([-2],), ([-3, 0, -5],)])
def maxProduct(nums):
    low = high = best = nums[0]
    for x in nums[1:]:
        candidates = (x, x*low, x*high)
        low, high = min(candidates), max(candidates)
        best = max(best, high)
    return best


def _break(s, words):
    return not s or any(s.startswith(w) and _break(s[len(w):], words) for w in words)


@exercise(108, "Can you concatenate one or more dictionary words to form s exactly? Words may be reused. All text is lowercase. Length of s is 1–300 and wordDict has 1–1000 distinct words of 1–20 letters.",
          "Which prefix boundaries can end a complete sequence of words?",
          [('redredfox', ['red', 'fox'])], lambda r, b: (_text(r, 300 if b else r.randint(1, 10)),
          sorted({_text(r, r.randint(1, 5)) for _ in range(100 if b else 7)})), _break,
          edges=[('abc', ['a', 'bc', 'ab']), ('aaaab', ['a', 'aa'])])
def wordBreak(s, wordDict):
    words = set(wordDict)
    limit = max(map(len, words))
    ok = [True] + [False]*len(s)
    for i in range(1, len(s)+1):
        ok[i] = any(ok[j] and s[j:i] in words for j in range(max(0, i-limit), i))
    return ok[-1]


@exercise(109, "Delete any elements without reordering the rest to obtain a strictly increasing sequence. Return its maximum length. There are 1–2500 signed integers between -10000 and 10000.",
          "For equal-length subsequences, which final value leaves more options?",
          [([-7, 4, -3, 5, 5],)], lambda r, b: _numbers(r, b, 2500, -100, 100),
          lambda a: max(len(p) for p in _parts(a) if list(p) == sorted(set(p))),
          edges=[([-3, -3],), ([3, 2, 1],)], module='gold/lis')
def lengthOfLIS(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


@exercise(110, "Can all elements of nums be divided into two groups of equal sum? Each of the 1–200 integers is between 1 and 100. Equal values at different indices are separate items.",
          "What sum must one group reach, and how can you avoid using an item twice?",
          [([3, 4, 2, 5],)], lambda r, b: _numbers(r, b, 200, 1, 100),
          lambda a: any(2*sum(p) == sum(a) for p in _parts(a)),
          edges=[([2],), ([1, 1, 4],), ([2, 2],)], module='gold/knapsack')
def canPartition(nums):
    total = sum(nums)
    if total % 2:
        return False
    target = total//2
    ok = [True] + [False]*target
    for x in nums:
        for i in range(target, x-1, -1):
            ok[i] = ok[i] or ok[i-x]
    return ok[-1]


@exercise(111, "Count routes from the top-left to the bottom-right cell of an m by n rectangle, stepping only right or down. Both dimensions are 1–100. Return the exact count.",
          "How many routes reach a cell in the first row?",
          [(3, 5)], lambda r, b: (r.randint(75, 100), 100) if b else (r.randint(1, 8), r.randint(1, 8)),
          lambda m, n: comb(m+n-2, m-1), edges=[(1, 1), (1, 7)], module='gold/paths-grids')
def uniquePaths(m, n):
    dp = [1]*n
    for _ in range(m-1):
        for j in range(1, n):
            dp[j] += dp[j-1]
    return dp[-1]


def _trades(prices):
    return max([0] + [prices[j] - prices[i] + _trades(prices[j+2:])
                      for i, j in combinations(range(len(prices)), 2)])


@exercise(113, "Buy or sell at most one share per day at prices[i], never holding more than one share. After selling, you cannot buy the next day. Start and finish with no shares. Maximize profit over 1–5000 prices in 0–1000.",
          "Which states distinguish a sale today from an earlier sale?",
          [([3, 7, 1, 2, 6],)], lambda r, b: _numbers(r, b, 5000, 0, 1000),
          _trades, edges=[([1],), ([1, 4, 0, 3],)])
def maxProfit(prices):
    free, holding, sold = 0, -prices[0], 0
    for x in prices[1:]:
        free, holding, sold = max(free, sold), max(holding, free-x), holding+x
    return max(free, sold)


def _ways(amount, coins):
    if not coins:
        return int(amount == 0)
    return sum(_ways(amount-i, coins[1:]) for i in range(0, amount+1, coins[0]))


@exercise(114, "Count distinct ways to pay amount (0–5000) with unlimited coins of 1–300 distinct denominations in 1–5000. Order is irrelevant. The empty selection pays zero. Return the exact count.",
          "Which loop order prevents counting a reordered collection twice?",
          [(8, [2, 4, 5])], lambda r, b: (5000, r.sample(range(1, 2000), 200)) if b else
          (r.randint(0, 20), r.sample(range(1, 10), r.randint(1, 5))), _ways,
          edges=[(0, [4]), (3, [2])], module='gold/knapsack')
def change(amount, coins):
    ways = [1] + [0]*amount
    for coin in coins:
        for j in range(coin, amount+1):
            ways[j] += ways[j-coin]
    return ways[amount]


@exercise(115, "Place either + or - before every number, including zeros. How many sign assignments evaluate to target (-1000 to 1000)? There are 1–20 nonnegative values with total at most 1000.",
          "How do both signs contribute when the next number is zero?",
          [([2, 2, 0, 1], 1)], lambda r, b: (_numbers(r, b, 20, 0, 6)[0], r.randint(-10, 10)),
          lambda a, t: sum(sum(row) == t for row in product(*[(x, -x) for x in a])),
          edges=[([0, 0], 0), ([2], -2)], module='gold/knapsack')
def findTargetSumWays(nums, target):
    ways = Counter({0: 1})
    for x in nums:
        nxt = Counter()
        for total, count in ways.items():
            nxt[total+x] += count
            nxt[total-x] += count
        ways = nxt
    return ways[target]


def _weave(r, big):
    left, right = (_text(r, 100 if big else r.randint(0, 5)) for _ in range(2))
    slots = set(r.sample(range(len(left)+len(right)), len(left)))
    a, b = iter(left), iter(right)
    s = "".join(next(a if i in slots else b) for i in range(len(left)+len(right)))
    return left, right, s if r.randrange(2) else _text(r, len(s))


def _interleaves(a, b, s):
    for p in combinations(range(len(s)), len(a)):
        if ''.join(s[i] for i in p) == a and ''.join(x for i, x in enumerate(s) if i not in p) == b:
            return True
    return False


@exercise(116, "Can s3 be made by repeatedly taking the next character of either s1 or s2 until both are exhausted? Lowercase strings, lengths 0–100 for each source and 0–200 for s3.",
          "If you have consumed i and j characters, which output position comes next?",
          [('ace', 'bd', 'abcde')], _weave, _interleaves,
          edges=[('', '', ''), ('a', '', ''), ('ab', 'ac', 'acab')])
def isInterleave(s1, s2, s3):
    if len(s1)+len(s2) != len(s3):
        return False
    dp = [True] + [False]*len(s2)
    for i in range(len(s1)+1):
        for j in range(len(s2)+1):
            if i or j:
                x = s3[i+j-1]
                dp[j] = (i > 0 and dp[j] and s1[i-1] == x) or (j > 0 and dp[j-1] and s2[j-1] == x)
    return dp[-1]


def _increasing(grid):
    def visit(i, j):
        return 1 + max((visit(x, y) for x, y in ((i-1, j), (i+1, j), (i, j+1), (i, j-1))
                        if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and grid[x][y] > grid[i][j]), default=0)
    return max(visit(i, j) for i, row in enumerate(grid) for j in range(len(row)))


def _grid(r, big):
    rows, cols = (200, 200) if big else (r.randint(1, 4), r.randint(1, 4))
    return ([r.choices(range(100000 if big else 6), k=cols) for _ in range(rows)],)


@exercise(117, "Start anywhere in a matrix and move one cell up, down, left or right to a strictly larger number. Return the greatest number of cells in such a path. 1–200 rows and columns, values 0–2147483647.",
          "In what order could you process cells so that all smaller neighbors are already solved?",
          [([[2, 5], [1, 7]],)], _grid, _increasing, edges=[([[7, 7]],), ([[3]],)], module='gold/toposort')
def longestIncreasingPath(matrix):
    m, n = len(matrix), len(matrix[0])
    best = [[1]*n for _ in range(m)]
    for v, i, j in sorted((v, i, j) for i, row in enumerate(matrix) for j, v in enumerate(row)):
        for x, y in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
            if 0 <= x < m and 0 <= y < n and matrix[x][y] < v:
                best[i][j] = max(best[i][j], 1 + best[x][y])
    return max(map(max, best))


@exercise(118, "How many ways can you select increasing indices in s to spell t? Count selections, even when the characters repeat. Both strings contain 1–1000 case-sensitive letters. Return the exact count.",
          "Can a matching source character also be skipped?",
          [('baba', 'ba')], lambda r, b: (_text(r, 1000 if b else r.randint(1, 9)), _text(r, 300 if b else r.randint(1, 5))),
          lambda s, t: sum(''.join(p) == t for p in combinations(s, len(t))),
          edges=[('aa', 'aaa'), ('aaaa', 'aa')])
def numDistinct(s, t):
    dp = [1] + [0]*len(t)
    for ch in s:
        for j in range(len(t), 0, -1):
            if t[j-1] == ch:
                dp[j] += dp[j-1]
    return dp[-1]


def _edits(a, b):
    if not a or not b:
        return len(a)+len(b)
    if a[0] == b[0]:
        return _edits(a[1:], b[1:])
    return 1 + min(_edits(a[1:], b), _edits(a, b[1:]), _edits(a[1:], b[1:]))


@exercise(119, "Turn word1 into word2 using as few edits as possible. One edit inserts, deletes or substitutes one character. Return the minimum count. Both words contain 0–500 lowercase letters.",
          "What is the cost of reaching a prefix when the other prefix is empty?",
          [('plate', 'late')], lambda r, b: tuple(_text(r, 500 if b else r.randint(0, 5)) for _ in range(2)),
          _edits, edges=[('', 'abc'), ('', ''), ('abc', 'abc')])
def minDistance(word1, word2):
    dp = list(range(len(word2)+1))
    for i, x in enumerate(word1, 1):
        row = [i]
        for j, y in enumerate(word2, 1):
            row.append(min(row[-1]+1, dp[j]+1, dp[j-1]+(x != y)))
        dp = row
    return dp[-1]


def _burst(a):
    padded = [1] + a + [1]
    return max((prod(padded[i:i+3]) + _burst(a[:i]+a[i+1:]) for i in range(len(a))), default=0)


@exercise(120, "Pop all balloons in any order. A pop earns the product of its number and the numbers of its current neighbors, with missing neighbors worth 1. The row closes up after each pop. Maximize total earnings. 1–300 numbers in 0–100.",
          "Which neighbors are guaranteed to remain if you choose the last balloon inside an interval?",
          [([3, 2, 4],)], lambda r, b: _numbers(r, b, 300, 0, 100, small=6),
          _burst, edges=[([0],), ([4, 0, 5],)], module='gold/dp-ranges')
def maxCoins(nums):
    values = [1] + nums + [1]
    n = len(values)
    dp = [[0]*n for _ in range(n)]
    for size in range(2, n):
        for i in range(n-size):
            j = i + size
            ends = values[i]*values[j]
            dp[i][j] = max(dp[i][k] + ends*values[k] + dp[k][j] for k in range(i+1, j))
    return dp[0][-1]


def _pattern(r, big):
    n = 10 if big else r.randint(1, 6)
    return _text(r, 20 if big else r.randint(1, 8)), ''.join(r.choice('abc.') + r.choice(['', '*']) for _ in range(n))


def _regex(s, p):
    import re
    return re.fullmatch(p, s) is not None


@exercise(121, "Does pattern p match all of s? A dot matches any single lowercase letter. A star after a letter or dot repeats it zero or more times. Both lengths are 1–20, s is lowercase and p is valid. Implement the matcher without a regex library.",
          "For a starred atom, what are the two choices before consuming the next character?",
          [('bbac', 'b*.c')], _pattern, _regex,
          edges=[('abc', '.*'), ('abc', 'b'), ('a', 'ab*')])
def isMatch(s, p):
    @lru_cache(None)
    def visit(i, j):
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in ('.', s[i])
        if j+1 < len(p) and p[j+1] == '*':
            return visit(i, j+2) or (first and visit(i+1, j))
        return first and visit(i+1, j+1)

    return visit(0, 0)


# Greedy choices

def _hops(nums):
    queue = deque([(0, 0)])
    visited = {0}
    while queue:
        i, steps = queue.popleft()
        if i == len(nums)-1:
            return steps
        for j in range(i+1, min(i+nums[i]+1, len(nums))):
            if j not in visited:
                visited.add(j)
                queue.append((j, steps+1))
    return -1


@exercise(123, "From index 0, a jump at i moves forward by any positive distance up to nums[i]. Can you reach the last index? Length 1–10000, entries 0–100000.",
          "What single boundary describes all reachable positions so far?",
          [([2, 0, 1, 0],)], lambda r, b: _numbers(r, b, 10000, 0, 5),
          lambda nums: _hops(nums) >= 0, edges=[([0],), ([1, 0, 2],)])
def canJump(nums):
    reach = 0
    for i, x in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i+x)
    return True


@exercise(124, "Starting at index 0, return the minimum jumps needed to reach the last index. A jump from i moves forward by 1 through nums[i]. A route exists. Length 1–10000, entries 0–1000.",
          "How far can you reach using exactly one more jump than the current layer?",
          [([3, 2, 4, 1, 0, 1],)], lambda r, b: _numbers(r, b, 10000, 1, 6),
          _hops, edges=[([0],), ([2, 0, 1, 0],)])
def jump(nums):
    steps = boundary = reach = 0
    for i in range(len(nums)-1):
        reach = max(reach, i+nums[i])
        if i == boundary:
            steps += 1
            boundary = reach
    return steps


def _stations(r, big):
    gas, = _numbers(r, big, 100000)
    return gas, r.choices(range(31), k=len(gas))


def _circuit(gas, cost):
    for start in range(len(gas)):
        tank = 0
        for i in range(start, start+len(gas)):
            j = i % len(gas)
            tank += gas[j] - cost[j]
            if tank < 0:
                break
        else:
            return start
    return -1


def _valid_start(args, got, exp):
    gas, cost = args
    if type(got) is not int or not 0 <= got < len(gas):
        return type(got) is int and got == exp == -1
    fuel = 0
    for i in range(got, got+len(gas)):
        j = i % len(gas)
        fuel += gas[j] - cost[j]
        if fuel < 0:
            return False
    return True


@exercise(125, "Station i gives gas[i] fuel and the trip to the next station costs cost[i]. The last station leads to station 0. Start empty with unlimited capacity. Return any zero-based starting station allowing a full lap without running out, or -1. Equal lengths 1–100000, entries 0–10000.",
          "If a segment first goes negative at its end, could starting later within it help?",
          [([1, 4, 2], [3, 2, 2])], _stations,
          _circuit, edges=[([2], [3]), ([0, 0], [0, 0])], check=_valid_start)
def canCompleteCircuit(gas, cost):
    total = tank = start = 0
    for i, (g, c) in enumerate(zip(gas, cost)):
        total += g-c
        tank += g-c
        if tank < 0:
            start = i+1
            tank = 0
    return start if total >= 0 else -1


def _groups(hand, size):
    if not hand:
        return True
    for indices in combinations(range(len(hand)), size):
        row = sorted(hand[i] for i in indices)
        if row == list(range(row[0], row[0]+size)) and _groups([x for i, x in enumerate(hand) if i not in indices], size):
            return True
    return False


@exercise(126, "Can all cards in hand be divided into groups of groupSize consecutive integers? A card may be used only once. There are 1–10000 cards in 0–1000000000. Group size is between 1 and the hand length.",
          "Which position must the smallest remaining card occupy in its group?",
          [([5, 4, 6, 7, 5, 6], 3)], lambda r, b: (list(range(10000)), r.choice([4, 100, 500])) if b else
          (r.choices(range(6), k=8), r.randint(1, 5)), _groups,
          edges=[([1, 1, 2, 3], 2), ([6], 1)])
def isNStraightHand(hand, groupSize):
    counts = Counter(hand)
    for x in sorted(counts):
        need = counts[x]
        if need:
            for y in range(x, x+groupSize):
                if counts[y] < need:
                    return False
                counts[y] -= need
    return True


@exercise(127, "Choose a nonempty subset of triplets. Its result is the three coordinate-wise maxima. Can that result equal target? There are 1–100000 triples. Each coordinate is between 1 and 1000.",
          "Which triples would irreversibly exceed the target?",
          [([[5, 1, 2], [2, 3, 4]], [5, 3, 4])],
          lambda r, b: ([r.choices(range(1, 8), k=3) for _ in range(100000 if b else r.randint(1, 7))], r.choices(range(1, 8), k=3)),
          lambda a, t: any(list(map(max, zip(*p))) == t for p in _parts(a) if p),
          edges=[([[5, 1, 1], [2, 3, 4]], [2, 1, 4])])
def mergeTriplets(triplets, target):
    best = [0]*3
    for row in triplets:
        if all(x <= y for x, y in zip(row, target)):
            best = list(map(max, row, best))
    return best == target


def _labels(s):
    cuts = [i for i in range(len(s)+1) if set(s[:i]).isdisjoint(s[i:])]
    return [y-x for x, y in zip(cuts, cuts[1:])]


@exercise(128, "Divide s into as many nonempty consecutive pieces as possible while keeping every occurrence of each letter in a single piece. Return the piece lengths in order. 1–500 lowercase letters.",
          "How far must a segment extend once you see a particular letter?",
          [('xyxzkk',)], lambda r, b: (_text(r, 500 if b else r.randint(1, 12), 'abcdef'),),
          _labels, edges=[('abba',), ('abcd',)])
def partitionLabels(s):
    last = {x: i for i, x in enumerate(s)}
    start = end = 0
    out = []
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            out.append(i-start+1)
            start = i+1
    return out


def _stars(s):
    if '*' not in s:
        return _balanced(s)
    return any(_stars(s.replace('*', x, 1)) for x in ('', '(', ')'))


@exercise(129, "Can s become balanced parentheses by independently replacing each * with (, ) or nothing? No prefix may have more closes than opens and totals must match. Length 1–100, using only (, ) and *.",
          "What are the smallest and largest feasible counts of unmatched openings?",
          [('(*))',)], lambda r, b: (_text(r, 100 if b else r.randint(1, 8), '()*'),),
          _stars, edges=[(')*',), ('*(',), ('*',)])
def checkValidString(s):
    low = high = 0
    for ch in s:
        low = max(0, low + (1 if ch == '(' else -1))
        high += -1 if ch == ')' else 1
        if high < 0:
            return False
    return low == 0


# Interval conventions differ for closed ranges and reservations.

def _ranges(r, big, minimum=1):
    n = 10000 if big else r.randint(minimum, 8)
    limit = 99990 if big else 20
    return ([[x, x+r.randint(1, 10)] for x in r.choices(range(limit), k=n)],)


def _insert_input(r, big):
    starts = sorted(r.sample(range(0, 100000, 10) if big else range(0, 30, 5), 10000 if big else r.randint(0, 6)))
    return [[x, x+r.randint(0, 4)] for x in starts], sorted(r.choices(range(100001 if big else 30), k=2))


def _joined(ranges):
    result = []
    pending = list(ranges)
    while pending:
        a, b = pending.pop()
        while True:
            for i, (x, y) in enumerate(pending):
                if x <= b and a <= y:
                    a, b = min(a, x), max(b, y)
                    pending.pop(i)
                    break
            else:
                break
        result.append([a, b])
    return sorted(result)


@exercise(130, "Insert newInterval into 0–10000 closed ranges already sorted and disjoint. Merge any overlaps, including shared endpoints. Return disjoint ranges in ascending order. Each range is [start, end] with 0 ≤ start ≤ end ≤ 100000.",
          "Which ranges end before the new one begins, and which start after it ends?",
          [([[1, 3], [7, 8]], [3, 7])], _insert_input, lambda a, p: _joined(a+[p]),
          edges=[([], [1, 1]), ([[1, 5]], [2, 3])])
def insert(intervals, newInterval):
    out = []
    a, b = newInterval
    for i, (x, y) in enumerate(intervals):
        if y < a:
            out.append([x, y])
        elif x > b:
            return out + [[a, b]] + intervals[i:]
        else:
            a, b = min(a, x), max(b, y)
    return out + [[a, b]]


@exercise(131, "Return the union of 1–10000 closed ranges as a list of disjoint ranges in ascending order. Merge ranges sharing an endpoint. Inputs are [start, end] with 0 ≤ start ≤ end ≤ 100000 in any order.",
          "After sorting by start, which output range might the next one extend?",
          [([[7, 9], [1, 4], [2, 7]],)], _ranges, _joined,
          edges=[([[1, 1], [1, 1]],), ([[2, 4], [3, 3]],)])
def merge(intervals):
    out = []
    for a, b in sorted(intervals):
        if out and out[-1][1] >= a:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def _compatible(ranges):
    return all(b <= c or d <= a for (a, b), (c, d) in combinations(ranges, 2))


@exercise(132, "Remove the fewest intervals so none overlap. Touching at endpoints is allowed. Return how many you remove. There are 1–100000 pairs [start, end] with -100000 ≤ start < end ≤ 100000.",
          "Which possible first interval leaves the most room for the rest?",
          [([[1, 9], [2, 4], [4, 6]],)], _ranges,
          lambda a: len(a)-max(len(p) for p in _parts(a) if _compatible(p)),
          edges=[([[-3, 0], [0, 1]],), ([[1, 2], [1, 2]],)])
def eraseOverlapIntervals(intervals):
    end = -float('inf')
    removed = 0
    for x, y in sorted(intervals, key=lambda p: p[1]):
        if x < end:
            removed += 1
        else:
            end = y
    return removed


@exercise(133, "Can one person attend every meeting? Each pair [start, end] reserves the time from start up to but excluding end. You may attend consecutive meetings without a break. 0–10000 pairs, 0 ≤ start < end ≤ 100000.",
          "If meetings are sorted by start, which neighbors can expose a conflict?",
          [([[3, 8], [1, 3]],)], lambda r, b: _ranges(r, b, 0), _compatible,
          edges=[([],), ([[2, 5], [3, 4]],)])
def canAttendMeetings(intervals):
    meetings = sorted(intervals)
    return all(a[1] <= b[0] for a, b in zip(meetings, meetings[1:]))


@exercise(134, "Find the fewest rooms needed for all meetings. Each meeting occupies a room from start until just before end. A new meeting may start in the same room at end. There are 0–100000 pairs [start, end], 0 ≤ start < end ≤ 100000.",
          "At equal timestamps, should departures or arrivals be processed first?",
          [([[1, 7], [2, 5], [5, 9]],)], lambda r, b: _ranges(r, b, 0),
          lambda a: max((sum(x <= t < y for x, y in a) for t, _ in a), default=0),
          edges=[([],), ([[1, 3], [3, 6]],), ([[1, 2], [1, 2]],)])
def minMeetingRooms(intervals):
    events = [(x, 1) for x, y in intervals] + [(y, -1) for x, y in intervals]
    count = best = 0
    for _, change in sorted(events):
        count += change
        best = max(best, count)
    return best


@exercise(135, "For each query point return the size of the smallest closed interval containing it, or -1. Size of [a,b] is b-a+1. Keep query order. There are 1–100000 intervals and 1–100000 queries. Coordinates are integers from 1 to 10000000 with a ≤ b.",
          "As queries advance from left to right, which intervals can be discarded permanently?",
          [([[1, 9], [2, 4], [6, 6]], [6, 2, 10])],
          lambda r, b: ([[a+1, z+1] for a, z in _ranges(r, b)[0]], r.choices(range(1, 100001 if b else 30), k=10000 if b else 8)),
          lambda intervals, q: [min((b-a+1 for a, b in intervals if a <= x <= b), default=-1) for x in q],
          edges=[([[4, 4]], [4, 4, 3])], module='silver/priority-queues')
def minInterval(intervals, queries):
    out = [-1]*len(queries)
    ranges = sorted(intervals)
    heap = []
    j = 0
    for x, i in sorted((x, i) for i, x in enumerate(queries)):
        while j < len(ranges) and ranges[j][0] <= x:
            a, b = ranges[j]
            heappush(heap, (b-a+1, b))
            j += 1
        while heap and heap[0][1] < x:
            heappop(heap)
        if heap:
            out[i] = heap[0][0]
    return out
