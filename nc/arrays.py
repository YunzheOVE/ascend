"""Array, string, search, stack, bit and matrix exercises for the NeetCode collection."""
from bisect import bisect_right
from collections import Counter, defaultdict
from itertools import combinations
from math import isclose
from statistics import median

from .base import exercise


def numbers(lo, hi, minimum=1, large=10000):
    def gen(r, big):
        n = large if big else r.randint(minimum, 12)
        return (r.choices(range(lo, hi + 1), k=n),)
    return gen


def word(r, n, alphabet="abcdef"):
    return "".join(r.choices(alphabet, k=n))


def text(alphabet, large):
    return lambda r, big: (word(r, large if big else r.randrange(15), alphabet),)


def unordered_ints(args, got, expected):
    return (isinstance(got, list) and all(type(v) is int for v in got)
            and sorted(got) == sorted(expected))


def groups(args, got, expected):
    def canonical(rows):
        return sorted(sorted(row) for row in rows)
    return (isinstance(got, list) and all(isinstance(row, list) for row in got)
            and canonical(got) == canonical(expected))


def duplicates(r, big):
    n = 50000 if big else r.randrange(15)
    a = r.sample(range(-10**7, 10**7), n)
    if n > 1 and r.randrange(2):
        a[-1] = a[0]
    return (a,)


@exercise(1, "Return true if two different positions in nums hold the same value. "
          "There are 0 to 100000 integers with absolute value at most 10^9.",
          "How many different values would a duplicate-free array have?",
          [([8, -4, 8],), ([3, 0, -3],)], duplicates,
          lambda a: any(x == y for x, y in combinations(a, 2)), edges=[([],), ([2, 2],)])
def hasDuplicate(nums):
    return len(set(nums)) != len(nums)


def anagrams(r, big):
    n = 10000 if big else r.randint(1, 10)
    s = word(r, n)
    return s, "".join(r.sample(s, n)) if r.randrange(2) else word(r, n)


@exercise(2, "Could you rearrange all letters of s to spell t? Return a boolean. "
          "Each string has 1 to 50000 lowercase English letters.",
          "Which property of each letter survives a shuffle?",
          [("rescue", "secure"), ("bar", "barr")], anagrams,
          lambda a, b: sorted(a) == sorted(b), edges=[("mama", "maam"), ("aab", "abb")])
def isAnagram(s, t):
    return Counter(s) == Counter(t)


def pair_input(r, big):
    n = 10000 if big else r.randint(2, 12)
    # Only one even and one odd summand can yield the chosen odd target.
    a = [2 * x for x in r.sample(range(-9000, 9001), n - 1)]
    odd = 2 * r.randint(-999, 999) + 1
    target = odd + r.choice(a)
    a.append(odd)
    r.shuffle(a)
    return a, target


def pair_brute(a, target):
    return next([i, j] for i, j in combinations(range(len(a)), 2) if a[i] + a[j] == target)


@exercise(3, "Exactly one pair of distinct indices in nums adds to target. Return its two "
          "zero-based indices in ascending order. Length 2 to 10000. Values and target are signed integers within ±10^9.",
          "What earlier value completes the current one?", [([6, 3, -2, 9], 1)],
          pair_input, pair_brute, edges=[([4, 4], 8), ([0, 1, 0], 0)])
def twoSum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i


def word_list(r, big):
    return ([word(r, r.randrange(7), "abc") for _ in range(5000 if big else r.randint(1, 10))],)


def group_brute(words):
    out = []
    for s in words:
        for row in out:
            if Counter(row[0]) == Counter(s):
                row.append(s)
                break
        else:
            out.append([s])
    return out


@exercise(4, "Partition strs by anagram equivalence. Preserve duplicate entries. Both group order "
          "and word order are free. There are 1 to 10000 words of 0 to 100 lowercase English letters.",
          "Can two rearrangements share a single dictionary key?",
          [(["arc", "rat", "car", "tar", "rat"],)], word_list, group_brute,
          edges=[(["", "a", ""],)], check=groups)
def groupAnagrams(strs):
    buckets = defaultdict(list)
    for s in strs:
        buckets["".join(sorted(s))].append(s)
    return list(buckets.values())


def frequency_input(r, big):
    size = 300 if big else r.randint(1, 7)
    a = []
    for i, x in enumerate(r.sample(range(-1000, 1001), size)):
        a.extend([x] * (i + 1))
    r.shuffle(a)
    return a, r.randint(1, size)


@exercise(5, "Return the k distinct integers with highest occurrence counts, in any order. "
          "The selected set is unique. Length 1 to 100000, values within ±10000, k from 1 to the distinct count.",
          "Could a frequency itself be a bucket index?",
          [([1, -3, 5, -3, 5, 5], 2)], frequency_input,
          lambda a, k: sorted(set(a), key=a.count, reverse=True)[:k],
          edges=[([0, 0], 1), ([1, 2, 3, 3], 1)], check=unordered_ints)
def topKFrequent(nums, k):
    bins = [[] for _ in range(len(nums) + 1)]
    for value, count in Counter(nums).items():
        bins[count].append(value)
    out = []
    for row in reversed(bins):
        out.extend(row)
        if len(out) >= k:
            return out


def codec_brute(mode, data):
    if mode == "encode":
        return "".join("{}#{}".format(len(s), s) for s in data)
    words = []
    while data:
        size, _, tail = data.partition("#")
        words.append(tail[:int(size)])
        data = tail[int(size):]
    return words


def codec_case(r, big):
    values = [word(r, r.randrange(20), "#92:x \n") for _ in range(100 if big else r.randrange(6))]
    return ("encode", values) if r.randrange(2) else ("decode", codec_brute("encode", values))


@exercise(6, "Implement both directions of a string codec. For mode 'encode', data is a list of 0 to "
          "200 strings of at most 200 characters each. Emit each length in decimal, then #, then the "
          "unchanged string, joining all records without gaps. For 'decode', data is a valid encoded "
          "string. Return its list of strings. Lengths count Python characters.",
          "After a header, how many characters can you consume without examining them?",
          [("encode", ["x#", "", "9"]), ("decode", "2#x#0#1#9")], codec_case, codec_brute,
          edges=[("decode", ""), ("encode", []), ("decode", "10#0123456789")])
def codec(mode, data):
    if mode == "encode":
        return "".join(f"{len(s)}#{s}" for s in data)
    out = []
    i = 0
    while i < len(data):
        end = data.index("#", i)
        i, stop = end + 1, end + 1 + int(data[i:end])
        out.append(data[i:stop])
        i = stop
    return out


def products(r, big):
    a = r.choices([-1, 1], k=30000) if big else r.choices(range(-3, 4), k=r.randint(2, 10))
    if big:
        a[-2] = 0
    return (a,)


def product_brute(a):
    from math import prod
    return [prod(a[:i] + a[i+1:]) for i in range(len(a))]


@exercise(7, "For each position return the product of all the other entries. Use linear time and "
          "no division. Length 2 to 100000. Entries are integers within ±30. Prefix, suffix and output "
          "products fit signed 32-bit integers.",
          "What part of the product can a left-to-right pass supply?", [([2, -1, 5, 3],)],
          products, product_brute, edges=[([0, -2, 1],), ([2, 0, 0],)])
def productExceptSelf(nums):
    out = [1] * len(nums)
    prefix = suffix = 1
    for i, x in enumerate(nums):
        out[i] = prefix
        prefix *= x
    for i in reversed(range(len(nums))):
        out[i] *= suffix
        suffix *= nums[i]
    return out


def sudoku(r, big):
    digits = r.sample("123456789", 9)
    grid = [[digits[(3*i + i//3 + j) % 9] if big or r.random() < .6 else "."
             for j in range(9)] for i in range(9)]
    if r.randrange(2):
        grid[0][0] = grid[1][1] = "3"
    return (grid,)


def sudoku_brute(board):
    cells = [(i, j, x) for i, row in enumerate(board) for j, x in enumerate(row) if x != "."]
    return not any(x == y and (i == u or j == v or (i//3, j//3) == (u//3, v//3))
                   for (i, j, x), (u, v, y) in combinations(cells, 2))


@exercise(8, "A 9 by 9 character matrix uses '.' for unfilled cells and '1' through '9' for clues. "
          "Return whether no clue repeats in its row, column or aligned 3 by 3 box. Do not solve the puzzle.",
          "How could a row number and column number identify a box?",
          [([list(s) for s in ["..1......", ".1......."] + ["........."]*7],)], sudoku, sudoku_brute,
          edges=[([list(".........") for _ in range(9)],)])
def isValidSudoku(board):
    seen = set()
    for i, row in enumerate(board):
        for j, x in enumerate(row):
            if x == ".":
                continue
            for tag in (("row", i, x), ("col", j, x), ("box", i//3, j//3, x)):
                if tag in seen:
                    return False
                seen.add(tag)
    return True


def consecutive_brute(a):
    run = best = 0
    prev = None
    for x in sorted(set(a)):
        run = run + 1 if prev == x - 1 else 1
        best = max(best, run)
        prev = x
    return best


@exercise(9, "Return the longest run of consecutive integer values present anywhere in nums. "
          "Duplicates cannot extend it. Aim for linear time. Length 0 to 100000, values within ±10^9.",
          "Which values could begin a maximal run?", [([9, 4, 7, 5, 6, 4],)],
          numbers(-500, 500, 0), consecutive_brute, edges=[([],), ([1, 1],)])
def longestConsecutive(nums):
    values = set(nums)
    best = 0
    for x in values:
        if x - 1 not in values:
            end = x
            while end in values:
                end += 1
            best = max(best, end - x)
    return best


def palindrome_brute(s):
    letters = "".join(c.lower() for c in s if c.isalnum())
    return letters == letters[::-1]


@exercise(10, "Ignore punctuation, whitespace and letter case. Return whether the remaining letters "
          "and digits read the same backward. An empty remainder counts. Use up to 200000 printable ASCII characters.",
          "When can one end advance without comparing the two ends?",
          [("Was it a rat I saw?",), ("B4b5",)], text("abA1 ,.", 50000), palindrome_brute,
          edges=[("...",), ("0P",)])
def isPalindrome(s):
    i, j = 0, len(s) - 1
    while i < j:
        if not s[i].isalnum():
            i += 1
        elif not s[j].isalnum():
            j -= 1
        elif s[i].lower() != s[j].lower():
            return False
        else:
            i += 1
            j -= 1
    return True


def sorted_pair(r, big):
    a, t = pair_input(r, big)
    return sorted(a), t


@exercise(11, "The integers in numbers are sorted in nondecreasing order. Exactly one pair adds "
          "to target. Return its increasing one-based indices using constant extra memory. "
          "Length 2 to 30000. Integers and target within ±10^9.",
          "If the endpoint sum is too large, which endpoint cannot form a solution?",
          [([-5, -2, 2, 8], 6)], sorted_pair,
          lambda a, t: [i+1 for i in pair_brute(a, t)], edges=[([0, 0], 0)])
def twoSumSorted(numbers, target):
    i, j = 0, len(numbers)-1
    while i < j:
        total = numbers[i] + numbers[j]
        if total == target:
            return [i+1, j+1]
        if total < target:
            i += 1
        else:
            j -= 1


def triples(args, got, expected):
    return groups(args, got, expected) and all(type(v) is int for row in got for v in row)


@exercise(12, "List each distinct zero-sum triple of values once. Use three different positions. "
          "Any order is fine within and among triples. Length 3 to 3000. Values within ±100000.",
          "After fixing one value, what sum do the two remaining values need?",
          [([-4, 1, 3, 2, 2, 1],)], numbers(-25, 25, 3, 900),
          lambda a: [list(t) for t in set(combinations(sorted(a), 3)) if sum(t) == 0],
          edges=[([0, 0, 0, 0],), ([1, 2, 3],)], check=triples)
def threeSum(nums):
    a = sorted(nums)
    out = []
    for i, x in enumerate(a):
        if i and x == a[i-1]:
            continue
        lo, hi = i + 1, len(a) - 1
        while lo < hi:
            total = x + a[lo] + a[hi]
            if total < 0:
                lo += 1
            elif total > 0:
                hi -= 1
            else:
                out.append([x, a[lo], a[hi]])
                lo += 1
                hi -= 1
                while lo < hi and a[lo] == a[lo-1]:
                    lo += 1
    return out


@exercise(13, "Two vertical segments at indices i and j hold water up to the shorter height. "
          "Return the largest possible area, width times usable height. Length 2 to 100000. Heights 0 to 10000.",
          "Can narrowing the width help if you keep the shorter segment?", [([4, 1, 6, 3],)],
          numbers(0, 10000, 2, 50000),
          lambda h: max((j-i)*min(h[i], h[j]) for i, j in combinations(range(len(h)), 2)),
          edges=[([0, 0],), ([5, 5],)])
def maxArea(height):
    i, j = 0, len(height)-1
    best = 0
    while i < j:
        best = max(best, (j-i)*min(height[i], height[j]))
        if height[i] < height[j]:
            i += 1
        else:
            j -= 1
    return best


@exercise(14, "After rainfall, how many units of water stay between these unit-width columns? "
          "Water spills over either outer edge. Return the total. Length 1 to 20000. Heights 0 to 100000.",
          "Which side already has enough information to determine its water level?",
          [([3, 1, 2, 0, 4],)], numbers(0, 100000, 1, 20000),
          lambda h: sum(min(max(h[:i+1]), max(h[i:])) - x for i, x in enumerate(h)),
          edges=[([5],), ([1, 2, 3],)])
def trap(height):
    i, j = 0, len(height)-1
    left = right = total = 0
    while i <= j:
        left = max(left, height[i])
        right = max(right, height[j])
        if left <= right:
            total += left - height[i]
            i += 1
        else:
            total += right - height[j]
            j -= 1
    return total


@exercise(15, "Choose at most one purchase and one later sale. Return the largest profit, or zero "
          "if skipping is best. There are 1 to 100000 daily prices from 0 to 10000.",
          "If selling today, what single fact about earlier days matters?",
          [([8, 2, 5, 1, 3],)], numbers(0, 10000, 1, 50000),
          lambda a: max([0] + [y-x for x, y in combinations(a, 2)]), edges=[([8, 5, 4],), ([0],)])
def maxProfit(prices):
    low = prices[0]
    best = 0
    for x in prices:
        low = min(low, x)
        best = max(best, x-low)
    return best


def substrings(s):
    for i in range(len(s)):
        for j in range(i+1, len(s)+1):
            yield s[i:j]


@exercise(16, "Return the greatest length of a contiguous section of s with no repeated character. "
          "Length 0 to 50000. Spaces and punctuation count.",
          "What is the earliest possible start after seeing a repeated letter?",
          [("abcbd!",)], text("ABab! 2", 50000),
          lambda s: max((len(t) for t in substrings(s) if len(set(t)) == len(t)), default=0),
          edges=[("",), ("abba",)])
def lengthOfLongestSubstring(s):
    last = {}
    left = best = 0
    for i, c in enumerate(s):
        left = max(left, last.get(c, -1)+1)
        last[c] = i
        best = max(best, i-left+1)
    return best


def replace_case(r, big):
    s = word(r, 30000 if big else r.randint(1, 10), "ABCD")
    return s, r.randint(0, len(s))


@exercise(17, "You may change at most k letters in s. Return the length of the longest contiguous "
          "run you can make uniform. Use 1 to 100000 uppercase letters and 0 to len(s) edits.",
          "How many replacements would the most common letter in a window need?",
          [("ACCBAAC", 2)], replace_case,
          lambda s, k: max(len(t) for t in substrings(s) if len(t)-max(Counter(t).values()) <= k),
          edges=[("AC", 0), ("ABC", 3)])
def characterReplacement(s, k):
    counts = Counter()
    best = left = 0
    for i, c in enumerate(s):
        counts[c] += 1
        while i-left+1 - max(counts.values()) > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, i-left+1)
    return best


def pattern_case(r, big):
    return word(r, 300 if big else r.randint(1, 5)), word(r, 10000 if big else r.randint(1, 12))


@exercise(18, "Return whether some contiguous slice of s2 is a rearrangement of s1. "
          "Each input has 1 to 10000 lowercase English letters.",
          "What window size could match? Which two counts change on a slide?",
          [("art", "qatrp"), ("rr", "rar")], pattern_case,
          lambda s, t: any(sorted(t[i:i+len(s)]) == sorted(s) for i in range(len(t)-len(s)+1)),
          edges=[("xy", "x"), ("a", "a")])
def checkInclusion(s1, s2):
    need = Counter(s1)
    have = Counter()
    for i, c in enumerate(s2):
        have[c] += 1
        if i >= len(s1):
            have[s2[i-len(s1)]] -= 1
        if have == need:
            return True
    return False


def valid_window(args, got, expected):
    s, t = args
    return (type(got) is str and len(got) == len(expected) and got in s
            and (not expected or Counter(got) >= Counter(t)))


@exercise(19, "Return a shortest substring of s containing every letter of t with at least its "
          "requested multiplicity. Return an empty string if impossible. Ties are allowed. "
          "Both inputs have 1 to 100000 case-sensitive English letters.",
          "Once the window covers t, how far can its start move?",
          [("ApAxBAC", "ABA")], lambda r, b: pattern_case(r, b)[::-1],
          lambda s, t: min((x for x in substrings(s) if Counter(x) >= Counter(t)), key=len, default=""),
          edges=[("ABC", "aa"), ("abcba", "ab")], check=valid_window)
def minWindow(s, t):
    need = Counter(t)
    missing = len(t)
    left = start = 0
    size = len(s)+1
    for i, c in enumerate(s):
        if need[c] > 0:
            missing -= 1
        need[c] -= 1
        while not missing:
            if i-left+1 < size:
                start, size = left, i-left+1
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return "" if size > len(s) else s[start:start+size]


def sorted_case(r, big):
    a = sorted(r.sample(range(-10000, 10001), 10000 if big else r.randint(1, 12)))
    return a, r.choice([r.choice(a), r.randint(-10000, 10000)])


def index_of(a, t):
    return a.index(t) if t in a else -1


@exercise(21, "Find target in a strictly increasing integer list. Return its zero-based index or "
          "-1 in logarithmic time. Length 1 to 10000. Values and target within ±10000.",
          "Which indices remain possible after a failed midpoint comparison?",
          [([-5, 0, 8, 9], 8)], sorted_case, index_of,
          edges=[([1], 1), ([1, 3], 2), ([1, 3], 0), ([1, 3], 4)])
def search(nums, target):
    lo, hi = 0, len(nums)-1
    while lo <= hi:
        mid = (lo + hi)//2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid+1
        else:
            hi = mid-1
    return -1


def search_grid(r, big):
    m, n = (100, 100) if big else (r.randint(1, 5), r.randint(1, 5))
    a = sorted(r.sample(range(-10000, 10001), m*n))
    return [a[i:i+n] for i in range(0, len(a), n)], r.choice([r.choice(a), 0])


@exercise(22, "Rows of matrix are nondecreasing and every new row starts above the previous row's "
          "last value. Return whether target occurs in O(log(rows * columns)) time. "
          "Both dimensions are 1 to 100. Entries and target within ±10000.",
          "How does a flat index translate to a row and column?",
          [([[1, 2], [5, 6]], 3)], search_grid,
          lambda a, t: any(t in row for row in a), edges=[([[1, 1]], 1), ([[0], [5]], 5)])
def searchMatrix(matrix, target):
    n = len(matrix[0])
    lo, hi = 0, n*len(matrix)-1
    while lo <= hi:
        mid = (lo+hi)//2
        x = matrix[mid//n][mid%n]
        if x == target:
            return True
        if x < target:
            lo = mid+1
        else:
            hi = mid-1
    return False


def bananas(r, big):
    a = [r.randint(1, 10**9 if big else 30) for _ in range(10000 if big else r.randint(1, 8))]
    return a, r.randint(len(a), 4*len(a))


@exercise(23, "Koko chooses one pile each hour and eats up to k bananas from it. An hour ends even "
          "if that pile runs out early. Return the smallest positive integer k that clears all piles in "
          "at most h hours. There are 1 to 10000 piles of 1 to 10^9 bananas. len(piles) <= h <= 10^9.",
          "If one speed works, what do you know about every higher speed?",
          [([2, 9, 6], 6)], bananas,
          lambda a, h: next(k for k in range(1, max(a)+1) if sum(1+(x-1)//k for x in a) <= h),
          edges=[([9, 10], 2), ([1], 10**9)])
def minEatingSpeed(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        k = (lo+hi)//2
        if sum((x+k-1)//k for x in piles) <= h:
            hi = k
        else:
            lo = k+1
    return lo


def rotated(r, big):
    a = sorted(r.sample(range(-10000, 10001), 5000 if big else r.randint(1, 12)))
    i = r.randrange(len(a))
    return a[i:]+a[:i], r.choice([r.choice(a), 0])


@exercise(24, "A strictly increasing list was rotated by an unknown number of positions, possibly "
          "zero. Find its minimum value in logarithmic time. Length 1 to 5000. Integers within ±10000.",
          "Which side contains the minimum if the midpoint exceeds the final value?",
          [([8, 9, 2, 5],)], lambda r, b: (rotated(r, b)[0],), min, edges=[([2],), ([1, 3],)])
def findMin(nums):
    lo, hi = 0, len(nums)-1
    while lo < hi:
        mid = (lo+hi)//2
        if nums[mid] > nums[hi]:
            lo = mid+1
        else:
            hi = mid
    return nums[lo]


@exercise(25, "A strictly increasing list was rotated, possibly by zero positions. Locate target "
          "in logarithmic time. Return its current zero-based index or -1. Length 1 to 5000. Integers within ±10000.",
          "Which half is still sorted, and is the target inside its bounds?",
          [([4, 7, 9, 1, 2], 1)], rotated, index_of, edges=[([1], 2), ([3, 1], 3)])
def searchRotated(nums, target):
    lo, hi = 0, len(nums)-1
    while lo <= hi:
        mid = (lo+hi)//2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            go_left = nums[lo] <= target < nums[mid]
        else:
            go_left = not (nums[mid] < target <= nums[hi])
        if go_left:
            hi = mid-1
        else:
            lo = mid+1
    return -1


def time_case(r, big):
    n = 20000 if big else r.randint(1, 20)
    return ([["set", r.choice("ab"), str(i), i] if r.randrange(2) else
             ["get", r.choice("abc"), r.randint(1, n)] for i in range(1, n+1)],)


def time_brute(ops):
    updates = []
    out = []
    for op, k, *tail in ops:
        if op == "set":
            updates.append((k, *tail))
        else:
            out.append(next((v for key, v, t in reversed(updates) if key == k and t <= tail[0]), ""))
    return out


@exercise(26, "Process 1 to 100000 operations in order. ['set', key, value, t] records a string value "
          "for a string key at integer time t. Set times strictly increase. ['get', key, t] asks for the "
          "latest value recorded at or before t, or the empty string. Return only get results, in order. "
          "Times range from 1 to 10^7.",
          "Which boundary in a key's timestamp history represents the last eligible update?",
          [([["set", "x", "a", 4], ["get", "x", 3], ["get", "x", 7]],)], time_case, time_brute,
          edges=[([["set", "a", "1", 1], ["set", "a", "2", 2], ["get", "a", 1]],)])
def timeMap(operations):
    times = defaultdict(list)
    values = defaultdict(list)
    out = []
    for op, k, *args in operations:
        if op == "set":
            times[k].append(args[1])
            values[k].append(args[0])
        else:
            i = bisect_right(times[k], args[0])
            out.append(values[k][i-1] if i else "")
    return out


def median_case(r, big):
    a = sorted(r.choices(range(-100, 101), k=1000 if big else r.randint(1, 10)))
    b = sorted(r.choices(range(-100, 101), k=800 if big else r.randrange(10)))
    return (a, b) if r.randrange(2) else (b, a)


def numeric(args, got, expected):
    return type(got) in (int, float) and isclose(got, expected, rel_tol=1e-6, abs_tol=1e-8)


@exercise(27, "Return the median of both sorted lists together in logarithmic time. For even totals "
          "average the middle two values. Lists are nondecreasing, each with 0 to 1000 integers within "
          "±10^6, and at least one list is nonempty.",
          "If the left half takes i elements from the first list, how many must come from the other?",
          [([1, 4], [2, 7])], median_case, lambda a, b: median(a+b),
          edges=[([], [2]), ([1], [1]), ([4, 5], [1, 2])], check=numeric)
def findMedianSortedArrays(nums1, nums2):
    a, b = sorted((nums1, nums2), key=len)
    n = len(a)+len(b)
    lo, hi = 0, len(a)
    while lo <= hi:
        i = (lo+hi)//2
        j = (n+1)//2-i
        x = a[i-1] if i else -float("inf")
        y = b[j-1] if j else -float("inf")
        u = a[i] if i < len(a) else float("inf")
        v = b[j] if j < len(b) else float("inf")
        if x > v:
            hi = i-1
        elif y > u:
            lo = i+1
        else:
            return max(x, y) if n%2 else (max(x, y)+min(u, v))/2


def brackets_brute(s):
    while s:
        shorter = s.replace("()", "").replace("[]", "").replace("{}", "")
        if shorter == s:
            return False
        s = shorter
    return True


@exercise(39, "Return whether every opening bracket has a closing bracket of the same kind, "
          "with properly nested pairs. s has up to 10000 characters from ()[]{}.",
          "Which opening bracket must the next closing bracket match?",
          [("{[]()}",), ("[(])",)], text("()[]{}", 10000), brackets_brute,
          edges=[(")",), ("(",), ("()"*30,)])
def isValid(s):
    match = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in s:
        if c in match:
            if not stack or stack.pop() != match[c]:
                return False
        else:
            stack.append(c)
    return not stack


def stack_case(r, big):
    count = 0
    ops = []
    for _ in range(20000 if big else r.randint(2, 20)):
        op = r.choice(["push", "push", "pop", "top", "getMin"]) if count else "push"
        if op == "push":
            count += 1
            ops.append([op, r.randint(-5, 5)])
        else:
            count -= op == "pop"
            ops.append([op])
    return (ops,)


def stack_brute(ops):
    a, out = [], []
    for op in ops:
        if op[0] == "push":
            a.append(op[1])
        elif op[0] == "pop":
            a.pop()
        else:
            out.append(a[-1] if op[0] == "top" else min(a))
    return out


@exercise(40, "Process 1 to 30000 stack operations in constant time each. ['push', x] adds a signed "
          "32-bit integer. ['pop'] removes the top. Return only the results of ['top'] and ['getMin'] "
          "in order, for the current top and smallest value. Operations are valid.",
          "What extra value could you store with each push to undo a minimum change?",
          [([["push", 5], ["push", 1], ["getMin"], ["pop"], ["top"]],)], stack_case, stack_brute,
          edges=[([["push", 0], ["push", 0], ["pop"], ["getMin"]],)])
def minStack(operations):
    stack, out = [], []
    for op in operations:
        if op[0] == "push":
            x = op[1]
            stack.append((x, min(x, stack[-1][1]) if stack else x))
        elif op[0] == "pop":
            stack.pop()
        else:
            out.append(stack[-1][0 if op[0] == "top" else 1])
    return out


def postfix_case(r, big):
    tokens = [str(r.randint(-8, 8))]
    for _ in range(4000 if big else r.randrange(6)):
        tokens.extend([str(r.randint(1, 8)), r.choice("+-/" if big else "+-*/")])
    return (tokens,)


def postfix_brute(tokens):
    items = iter(reversed(tokens))

    def read():
        op = next(items)
        if op not in {"+", "-", "*", "/"}:
            return int(op)
        y, x = read(), read()
        if op == "/":
            return abs(x)//abs(y) * (-1 if (x < 0) != (y < 0) else 1)
        return {"+": x+y, "-": x-y, "*": x*y}[op]
    return read()


@exercise(41, "Evaluate a valid postfix expression of up to 10000 string tokens. Each operator "
          "(+, -, *, /) follows its two operands. Operands are decimal integers. Division truncates "
          "toward zero, divisors are nonzero and all values fit signed 32-bit integers.",
          "In which order do you retrieve the operands of subtraction?",
          [(["5", "-2", "/", "6", "+"],)], postfix_case, postfix_brute,
          edges=[(["-3"],), (["8", "3", "2", "*", "-"],)])
def evalRPN(tokens):
    stack = []
    for t in tokens:
        if t not in {"+", "-", "*", "/"}:
            stack.append(int(t))
            continue
        b, a = stack.pop(), stack.pop()
        if t == "+":
            stack.append(a+b)
        elif t == "-":
            stack.append(a-b)
        elif t == "*":
            stack.append(a*b)
        else:
            stack.append(int(a/b))
    return stack[0]


@exercise(42, "For each day return how many days pass until a strictly warmer day. Use zero when "
          "none follows. There are 1 to 100000 integer temperatures from 30 through 100.",
          "Which unresolved earlier days can today's reading settle?",
          [([50, 50, 53, 48],)], numbers(30, 100, 1, 50000),
          lambda a: [next((j-i for j in range(i+1, len(a)) if a[j] > x), 0) for i, x in enumerate(a)],
          edges=[([90, 80, 70],), ([50],)])
def dailyTemperatures(temperatures):
    pending = []
    out = [0]*len(temperatures)
    for i, x in enumerate(temperatures):
        while pending and temperatures[pending[-1]] < x:
            j = pending.pop()
            out[j] = i-j
        pending.append(i)
    return out


def cars(r, big):
    n = 30000 if big else r.randint(1, 10)
    return 3*n, r.sample(range(3*n), n), [r.randint(1, 100) for _ in range(n)]


def fleets_brute(target, position, speed):
    from fractions import Fraction
    times = [Fraction(target-x, s) for x, s in sorted(zip(position, speed))]
    return sum(t > max(times[i+1:], default=0) for i, t in enumerate(times))


@exercise(43, "Car i travels toward target from position[i] at speed[i]. Cars cannot pass. A car "
          "catching another slows to its pace and joins its fleet, even at the finish. Count arriving "
          "fleets. There are 1 to 100000 distinct starting positions from 0 to target-1. "
          "Speeds and target are integers from 1 to 10^6.",
          "When scanning from the finish backward, which arrival time blocks the next car?",
          [(12, [4, 8, 10], [4, 2, 3])], cars, fleets_brute,
          edges=[(10, [0, 5], [2, 1]), (5, [0], [1])])
def carFleet(target, position, speed):
    total = last = 0
    for x, v in sorted(zip(position, speed), reverse=True):
        t = (target-x)/v
        if t > last:
            total += 1
            last = t
    return total


@exercise(44, "A histogram consists of adjacent unit-width bars. Find the greatest area of a rectangle "
          "under the bars with its base on the horizontal axis. Length 1 to 100000. Heights 0 to 10000.",
          "When a shorter bar appears, which earlier heights can no longer extend right?",
          [([3, 4, 2, 6],)], numbers(0, 10000, 1, 50000),
          lambda a: max((j-i)*min(a[i:j]) for i, j in combinations(range(len(a)+1), 2)),
          edges=[([3, 3, 3],), ([0],), ([1, 2, 3],)])
def largestRectangleArea(heights):
    stack = []
    best = 0
    for i, h in enumerate(heights+[0]):
        start = i
        while stack and stack[-1][1] > h:
            start, height = stack.pop()
            best = max(best, height*(i-start))
        stack.append((start, h))
    return best


def singles(r, big):
    a = r.sample(range(-30000, 30001), 10000 if big else r.randint(1, 8))
    a += a[1:]
    r.shuffle(a)
    return (a,)


@exercise(136, "Every number except one occurs twice. Return the number that occurs once using "
          "constant extra memory. Length 1 to 30000. Integers within ±30000.",
          "Which bitwise operation cancels equal pairs?", [([8, 3, -4, 3, 8],)], singles,
          lambda a: next(x for x in a if a.count(x) == 1), edges=[([0],)])
def singleNumber(nums):
    result = 0
    for x in nums:
        result ^= x
    return result


def unsigned(r, big):
    return (r.getrandbits(32),)


@exercise(137, "Count the ones in the binary representation of the unsigned 32-bit integer n.",
          "Which set bit changes when you AND n with its predecessor?",
          [(42,), (0,)], unsigned, lambda n: bin(n).count("1"), edges=[(2**32-1,)])
def hammingWeight(n):
    count = 0
    while n:
        n &= n-1
        count += 1
    return count


@exercise(138, "For each integer from 0 through n inclusive, return its number of set bits, in "
          "ascending input order. Use linear time. n ranges from 0 to 100000.",
          "After removing the last bit, which earlier answer remains?",
          [(6,)], lambda r, b: (100000 if b else r.randrange(64),),
          lambda n: [bin(i).count("1") for i in range(n+1)], edges=[(0,)])
def countBits(n):
    counts = [0]*(n+1)
    for i in range(1, n+1):
        counts[i] = counts[i//2] + (i & 1)
    return counts


@exercise(139, "Reverse all 32 binary digits of unsigned integer n, including leading zeros. "
          "Return the resulting unsigned integer.",
          "Where should the original lowest bit appear after 32 steps?",
          [(3,)], unsigned, lambda n: int(f"{n:032b}"[::-1], 2), edges=[(0,), (1 << 31,)])
def reverseBits(n):
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


def missing_case(r, big):
    n = 10000 if big else r.randint(1, 10)
    return (r.sample(range(n+1), n),)


@exercise(140, "A list of n distinct integers comes from 0 through n inclusive. Find the absent "
          "integer using constant extra space. n ranges from 1 to 10000.",
          "What happens if you cancel every present number against its expected position?",
          [([0, 4, 3, 1],)], missing_case, lambda a: sum(range(len(a)+1))-sum(a),
          edges=[([0],), ([1],)])
def missingNumber(nums):
    result = len(nums)
    for i, x in enumerate(nums):
        result ^= i ^ x
    return result


@exercise(141, "Return the sum of two integers from -1000 to 1000 without using addition or subtraction.",
          "Which bits generate a carry, and where does each carry go?",
          [(-6, 11)], lambda r, b: (r.randint(-1000, 1000), r.randint(-1000, 1000)),
          lambda a, b: a+b, edges=[(-1, 1), (-4, -7), (0, 0)])
def getSum(a, b):
    mask = 0xffffffff
    while b:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    return a if a <= 0x7fffffff else ~(a ^ mask)


def reverse_brute(x):
    result = int(str(abs(x))[::-1]) * (-1 if x < 0 else 1)
    return result if -(2**31) <= result < 2**31 else 0


@exercise(142, "Reverse the decimal digits of signed 32-bit integer x, preserving its sign. "
          "Drop leading zeros in the result. Return 0 if it would overflow. Avoid wider integer storage.",
          "Can you detect overflow before appending another digit?",
          [(-780,)], lambda r, b: (r.randint(-2**31, 2**31-1),), reverse_brute,
          edges=[(-2147483648,), (0,), (1534236469,), (1463847412,)])
def reverse(x):
    out = 0
    sign = -1 if x < 0 else 1
    while x:
        digit = x % (sign*10)
        x //= 10
        if x < 0 and digit:
            x += 1
        if out > 214748364 or (out == 214748364 and digit > 7):
            return 0
        if out < -214748364 or (out == -214748364 and digit < -8):
            return 0
        out = out*10 + digit
    return out


def matrix_case(r, big, square=False):
    m = 20 if big else r.randint(1, 6)
    n = m if square else r.randint(1, 8)
    return ([r.choices(range(-8, 9), k=n) for _ in range(m)],)


@exercise(143, "Rotate an n by n integer matrix 90 degrees clockwise in place. Return the updated "
          "matrix for judging. n ranges from 1 to 20 and entries are within ±1000.",
          "Where does a row go after transposing and then reversing each row?",
          [([[1, 3], [2, 5]],)], lambda r, b: matrix_case(r, b, True),
          lambda a: [list(col) for col in zip(*a[::-1])], edges=[([[0]],)])
def rotate(matrix):
    for i in range(len(matrix)):
        for j in range(i):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
    return matrix


def spiral_brute(matrix):
    a, result = matrix[:], []
    while a:
        result.extend(a.pop(0))
        a = list(zip(*a))[::-1]
    return result


@exercise(144, "Return all entries of an integer matrix in clockwise spiral order, starting at the "
          "top left and moving right first. Each dimension ranges from 1 to 100. Entries within ±100.",
          "After tracing an edge, which boundary should move inward?",
          [([[1, 2, 3], [4, 5, 6]],)], matrix_case, spiral_brute,
          edges=[([[2], [3], [4]],), ([[1, 2, 3]],)])
def spiralOrder(matrix):
    top, bottom = 0, len(matrix)-1
    left, right = 0, len(matrix[0])-1
    result = []
    while top <= bottom and left <= right:
        result.extend(matrix[top][left:right+1])
        top += 1
        for i in range(top, bottom+1):
            result.append(matrix[i][right])
        right -= 1
        if top <= bottom:
            result.extend(matrix[bottom][left:right+1][::-1])
            bottom -= 1
        if left <= right:
            for i in range(bottom, top-1, -1):
                result.append(matrix[i][left])
            left += 1
    return result


def zero_brute(a):
    rows = {i for i, row in enumerate(a) if 0 in row}
    cols = {j for j, col in enumerate(zip(*a)) if 0 in col}
    return [[0 if i in rows or j in cols else x for j, x in enumerate(row)] for i, row in enumerate(a)]


@exercise(145, "For every original zero, clear its entire row and column to zero in place. Return "
          "the resulting matrix for judging. Each dimension is 1 to 200. Values are signed 32-bit integers.",
          "Can the first row and column store markers without losing their original zero information?",
          [([[5, 0, 3], [8, 4, 2]],)], matrix_case, zero_brute,
          edges=[([[0, 1], [1, 1]],), ([[1], [0]],)])
def setZeroes(matrix):
    first_row = 0 in matrix[0]
    first_col = any(row[0] == 0 for row in matrix)
    m, n = len(matrix), len(matrix[0])
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == 0:
                matrix[i][0] = matrix[0][j] = 0
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    if first_row:
        for j in range(n):
            matrix[0][j] = 0
    if first_col:
        for row in matrix:
            row[0] = 0
    return matrix


def happy_brute(n):
    seen = set()
    while n not in seen:
        seen.add(n)
        n = sum(int(x)**2 for x in str(n))
    return n == 1


@exercise(146, "Replace n repeatedly by the sum of its squared decimal digits. Return true if you "
          "reach 1, false if you loop elsewhere. Start with 1 <= n <= 2^31-1.",
          "What does seeing the same intermediate number twice imply?",
          [(13,), (4,)], lambda r, b: (r.randint(1, 2**31-1),), happy_brute, edges=[(1,)])
def isHappy(n):
    def step(x):
        total = 0
        while x:
            x, digit = divmod(x, 10)
            total += digit*digit
        return total
    slow, fast = n, step(n)
    while slow != fast:
        slow = step(slow)
        fast = step(step(fast))
    return slow == 1


def digits(r, big):
    return ([r.randint(1, 9)] + r.choices(range(10), k=99 if big else r.randrange(10)),)


@exercise(147, "A nonnegative integer is written as 1 to 100 decimal digits, most significant first, "
          "without extra leading zeros. Add one and return the new digit list.",
          "At which digit can a carry stop?", [([6, 9, 9],)], digits,
          lambda a: list(map(int, str(int(''.join(map(str, a)))+1))), edges=[([9, 9],), ([0],)])
def plusOne(digits):
    out = digits[:]
    for i in reversed(range(len(out))):
        if out[i] < 9:
            out[i] += 1
            return out
        out[i] = 0
    return [1]+out


def power_case(r, big):
    if big:
        return r.choice([-1.0, 1.0, 1.000000001]), r.randint(-2**31, 2**31-1)
    return r.choice([-2.0, 0.5, 1.25, -1.1]), r.randint(-12, 12)


@exercise(148, "Compute x raised to signed 32-bit integer n in logarithmic time without a power "
          "library or exponentiation operator. |x| < 100. If x is zero, n is positive. The answer "
          "has magnitude at most 10000. Relative tolerance 10^-6 or absolute tolerance 10^-8.",
          "What smaller power can be squared to obtain an even exponent?",
          [(2.5, -2)], power_case, lambda x, n: x**n, edges=[(-2, 3), (0, 5), (1, -2**31), (3, 0)],
          check=numeric, module="gold/modular")
def myPow(x, n):
    if n < 0:
        x, n = 1/x, -n
    out = 1.0
    while n:
        if n & 1:
            out *= x
        n >>= 1
        x *= x
    return out


def multiply_case(r, big):
    def operand():
        return str(r.randint(1, 9))+word(r, 199 if big else r.randrange(8), "0123456789")
    return operand(), operand()


@exercise(149, "Multiply two unsigned decimal strings, each 1 to 200 digits without unnecessary "
          "leading zeros. Return a decimal string. Do not convert either full operand to an integer.",
          "Which result position receives the product of digits at indices i and j?",
          [("308", "27")], multiply_case, lambda a, b: str(int(a)*int(b)), edges=[("0", "157"), ("99", "99")])
def multiply(num1, num2):
    digits = [0]*(len(num1)+len(num2))
    for i in reversed(range(len(num1))):
        for j in reversed(range(len(num2))):
            value = digits[i+j+1] + int(num1[i])*int(num2[j])
            digits[i+j+1] = value % 10
            digits[i+j] += value//10
    return "".join(map(str, digits)).lstrip("0") or "0"


def square_case(r, big):
    return ([[r.choice(["add", "add", "count"]), r.randrange(5), r.randrange(5)]
             for _ in range(2000 if big else r.randint(1, 16))],)


def square_brute(ops):
    points, out = [], []
    for op, x, y in ops:
        if op == "add":
            points.append((x, y))
        else:
            count = 0
            for triple in combinations(points, 3):
                corners = set(triple) | {(x, y)}
                xs = {a for a, b in corners}
                ys = {b for a, b in corners}
                if len(corners) == 4 and len(xs) == len(ys) == 2 and max(xs)-min(xs) == max(ys)-min(ys):
                    count += 1
            out.append(count)
    return out


@exercise(150, "Process 1 to 3000 operations. ['add', x, y] stores a point, allowing duplicates. "
          "['count', x, y] asks how many choices of three stored entries complete an axis-aligned "
          "square of positive area with this query point. The query adds nothing. Return only counts "
          "in order. Coordinates are integers from 0 through 1000.",
          "If one stored point is horizontally adjacent to the query, where can the other two lie?",
          [([["add", 2, 4], ["add", 4, 4], ["add", 2, 2], ["count", 4, 2]],)], square_case, square_brute,
          edges=[([["add", 0, 0], ["add", 0, 0], ["add", 1, 0], ["add", 0, 1], ["count", 1, 1]],)],
          module="bronze/rect-geo")
def detectSquares(operations):
    rows = defaultdict(Counter)
    out = []
    for op, x, y in operations:
        if op == "add":
            rows[y][x] += 1
            continue
        count = 0
        for other, copies in rows[y].items():
            width = other-x
            if width:
                for h in (y-width, y+width):
                    row = rows.get(h)
                    if row:
                        count += copies*row[x]*row[other]
        out.append(count)
    return out
