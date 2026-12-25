"""Original practice tasks for tries, heaps, caches and graphs.

Design tasks take a fresh trace per call. Only reads emit output.
"""
from collections import Counter, OrderedDict, defaultdict, deque
from functools import lru_cache
from heapq import heapify, heappop, heappush, heapreplace, nlargest, nsmallest
from itertools import combinations, product

from .base import exercise
from .nodes import Node


def cache_case(r, big):
    n = 10000 if big else 5
    return r.randint(1, n), [
        ['put', r.randrange(n), r.randrange(100)] if r.random() < .5
        else ['get', r.randrange(n)] for _ in range(50000 if big else 20)]


def cache_model(capacity, ops):
    recent, out = [], []
    for op, key, *value in ops:
        hit = next((entry for entry in recent if entry[0] == key), None)
        if op == 'get':
            out.append(hit[1] if hit else -1)
        if hit:
            recent.remove(hit)
        if hit or value:
            recent.insert(0, (key, value[0]) if value else hit)
        del recent[capacity:]
    return out


@exercise(36, 'Simulate an empty cache of capacity 1..10000. Each ["put", key, value] writes or replaces a nonnegative integer. A write or successful ["get", key] makes that key most recent. Evict the least recently used key on overflow. Return only get results, with -1 for misses. Up to 50000 operations on integer keys. Aim for constant average time per operation.',
          'Which two pieces of information let you locate a key and update its position?',
          [(2, [['put', 3, 5], ['put', 4, 6], ['get', 3], ['put', 7, 9], ['get', 4]])],
          cache_case, cache_model, edges=[(1, [['put', 2, 1], ['put', 2, 0], ['get', 2]])])
def lruCache(capacity, ops):
    cache, out = OrderedDict(), []
    for op, key, *value in ops:
        if op == 'put':
            cache[key] = value[0]
        else:
            out.append(cache.get(key, -1))
        if key in cache:
            cache.move_to_end(key)
        if len(cache) > capacity:
            cache.popitem(last=False)
    return out


def word(r, n):
    return ''.join(r.choices('abcd', k=n))


def trie_case(wild):
    def generate(r, big):
        data = []
        for _ in range(15000 if big else 10):
            w = word(r, r.randint(1, 8 if big else 4))
            data.append(['addWord' if wild else 'insert', w])
            q = r.choice([w, w[:-1] or w, word(r, 3)])
            if wild:
                q = ''.join('.' if i < 2 and r.random() < .4 else c for i, c in enumerate(q))
            data.append(['search' if wild or r.randrange(2) else 'startsWith', q])
        return (data,)
    return generate


def trie_model(ops):
    seen, out = set(), []
    for op, s in ops:
        if op in ('insert', 'addWord'):
            seen.add(s)
        elif op == 'startsWith':
            out.append(any(w.startswith(s) for w in seen))
        else:
            out.append(any(len(w) == len(s) and all(b in (a, '.') for a, b in zip(w, s)) for w in seen))
    return out


@exercise(60, 'Build an initially empty prefix tree. Process up to 30000 pairs [operation, word]. insert stores the word, search tests exact membership and startsWith tests whether any stored word begins with the given text. Return the booleans for queries only. Words have 1..50 lowercase English letters.',
          'How can a node distinguish a complete word from a partial path?',
          [([['insert', 'owl'], ['startsWith', 'ow'], ['search', 'ow'], ['insert', 'ow'], ['search', 'ow']],)],
          trie_case(False), trie_model)
def trie(ops):
    root, out = {}, []
    for op, s in ops:
        node = root
        if op == 'insert':
            for c in s:
                node = node.setdefault(c, {})
            node['#'] = True
        else:
            for c in s:
                node = node.get(c, {})
            out.append(bool(node) if op == 'startsWith' else '#' in node)
    return out


@exercise(61, 'Start with no words. Process up to 30000 pairs ["addWord", word] or ["search", pattern]. Return one boolean per search for whether the entire pattern matches a stored word. Strings have 1..25 lowercase English letters, with up to two letters replaced by dots in patterns. Each dot matches exactly one letter.',
          'When the next symbol is a dot, which child paths remain possible?',
          [([['search', '.'], ['addWord', 'lime'], ['search', 'l..e'], ['search', 'lim']],)],
          trie_case(True), trie_model)
def wordDictionary(ops):
    root, out = {}, []
    for op, s in ops:
        if op == 'addWord':
            node = root
            for c in s:
                node = node.setdefault(c, {})
            node['#'] = {}
        else:
            nodes = [root]
            for c in s:
                if c == '.':
                    nodes = [v for node in nodes for k, v in node.items() if k != '#']
                else:
                    nodes = [node[c] for node in nodes if c in node]
            out.append(any('#' in node for node in nodes))
    return out


def word_grid(r, big):
    n = 12 if big else 3
    return [list(word(r, n)) for _ in range(n)], sorted({
        word(r, r.randint(1, 10 if big else 5)) for _ in range(7000 if big else 12)})


def grid_words(board, words):
    def walk(i, j, s, used):
        if not s:
            return True
        if not (0 <= i < len(board) and 0 <= j < len(board[0])) or (i, j) in used or board[i][j] != s[0]:
            return False
        return any(walk(x, y, s[1:], used | {(i, j)}) for x, y in adjacent(i, j))
    return [w for w in words if any(walk(i, j, w, set()) for i, j in cells(board))]


def unordered(args, got, expected):
    return isinstance(got, list) and sorted(got) == sorted(expected)


@exercise(62, 'Find every dictionary word that can be traced on the board. Move one cell horizontally or vertically per letter, without reusing a cell within a word. Return each found word once in any order. Board dimensions 1..12. Up to 30000 distinct words of length 1..10. All letters are lowercase English.',
          'How can you stop a search as soon as no word has the current prefix?',
          [([list('pea'), list('orb')], ['pear', 'pea', 'rope', 'pop', 'ear'])],
          word_grid, grid_words, check=unordered)
def findWords(board, words):
    root, out = {}, []
    for w in words:
        node = root
        for c in w:
            node = node.setdefault(c, {})
        node['#'] = w

    def visit(i, j, parent):
        if not (0 <= i < len(board) and 0 <= j < len(board[0])):
            return
        c = board[i][j]
        if c not in parent:
            return
        node = parent[c]
        if '#' in node:
            out.append(node.pop('#'))
        board[i][j] = None
        for x, y in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
            visit(x, y, node)
        board[i][j] = c
        if not node:
            del parent[c]

    for i in range(len(board)):
        for j in range(len(board[0])):
            visit(i, j, root)
    return out


def ranked(r, big):
    n = 50000 if big else r.randint(1, 12)
    return [r.randint(-10000, 10000) for _ in range(n)], r.randint(1, n)


def stream_case(r, big):
    data, k = ranked(r, big)
    return k, data[:k-1], data[k-1:]


@exercise(73, 'Starting with nums, append each value of additions in order. After each append report the kth largest value seen, counting duplicates. Return those reports as a list. At most 50000 integers in total, each between -10000 and 10000. 1 <= k <= len(nums)+1.',
          'What can you discard after you have seen at least k values?',
          [(2, [1, 6], [2, 9, 9])], stream_case,
          lambda k, nums, additions: [sorted(nums + additions[:i])[-k] for i in range(1, len(additions)+1)])
def kthLargestStream(k, nums, additions):
    heap, out = [], []
    for i, x in enumerate(nums + additions):
        if len(heap) < k:
            heappush(heap, x)
        elif x > heap[0]:
            heapreplace(heap, x)
        if i >= len(nums):
            out.append(heap[0])
    return out


def smash(stones):
    s = sorted(stones)
    while len(s) > 1:
        s = sorted(s[:-2] + [s[-1] - s[-2]])
    return s[0]


@exercise(74, 'Repeatedly remove the two heaviest stones. If their masses differ, add one stone weighing the difference. Return the final mass or 0 if none remain. There are 1..1000 stones of integer mass 1..1000.',
          'Which structure exposes the next heaviest item after an insertion?',
          [([8, 1, 3, 5],)], lambda r, b: ([r.randint(1, 1000) for _ in range(1000 if b else r.randint(1, 9))],),
          smash, edges=[([5, 5],), ([1],)])
def lastStoneWeight(stones):
    heap = [-x for x in stones]
    heapify(heap)
    while len(heap) > 1:
        a, b = heappop(heap), heappop(heap)
        if a != b:
            heappush(heap, a-b)
    return -heap[0] if heap else 0


def closest_case(r, big):
    n = 10000 if big else r.randint(1, 12)
    return [[x, r.randint(-10000, 10000)] for x in r.sample(range(-10000, 10001), n)], r.randint(1, n)


def closest_check(args, got, expected):
    def distances(points):
        return sorted(x*x+y*y for x, y in points)
    return (isinstance(got, list) and Counter(map(tuple, got)) <= Counter(map(tuple, args[0]))
            and distances(got) == distances(expected))


@exercise(75, 'Return k points closest to (0,0) by Euclidean distance in any order. Ties can be resolved arbitrarily. Use each input occurrence at most once. 1 <= k <= len(points) <= 10000. Each point has two integer coordinates from -10000 to 10000.',
          'Can you compare distances without a square root?',
          [([[3, 0], [1, 1], [0, 2]], 2)], closest_case,
          lambda points, k: sorted(points, key=lambda p: p[0]**2+p[1]**2)[:k],
          edges=[([[0, 1], [1, 0]], 1)], check=closest_check)
def kClosest(points, k):
    return nsmallest(k, points, key=lambda p: p[0]*p[0] + p[1]*p[1])


@exercise(76, 'Return the value at rank k when nums is ordered largest first. Repeated values occupy separate ranks. 1 <= k <= len(nums) <= 100000. Values are integers from -10000 to 10000. Try to avoid sorting the whole list.',
          'How does the bounded range of possible values help with ranking?',
          [([4, 3, 6, 6, 1], 2)], ranked, lambda nums, k: sorted(nums)[-k])
def findKthLargest(nums, k):
    counts = Counter(nums)
    for x in range(max(nums), min(nums)-1, -1):
        k -= counts[x]
        if k <= 0:
            return x


def schedule_model(tasks, n):
    @lru_cache(None)
    def time(counts, waits):
        if not any(counts):
            return 0
        delay = min(w for c, w in zip(counts, waits) if c)
        return delay + 1 + min(time(
            tuple(c - (i == j) for j, c in enumerate(counts)),
            tuple(n if i == j else max(0, w-delay-1) for j, w in enumerate(waits)))
            for i, c in enumerate(counts) if c and waits[i] == delay)
    counts = tuple(Counter(tasks).values())
    return time(counts, (0,) * len(counts))


@exercise(77, 'Process 1..10000 tasks labeled A through Z in any order. Each slot holds one task or an idle. Equal labels need at least n intervening slots, 0 <= n <= 100. Return the minimum number of slots needed.',
          'If you lay down the most frequent label first, how much space must separate its copies?',
          [(list('ABAAA'), 2)], lambda r, b: (r.choices('ABCD', k=10000 if b else r.randint(1, 8)), r.randint(0, 6)),
          schedule_model)
def leastInterval(tasks, n):
    counts = Counter(tasks).values()
    peak = max(counts)
    return max(len(tasks), (peak-1)*(n+1) + sum(c == peak for c in counts))


def feed_case(r, big):
    ops = []
    for i in range(10000 if big else 40):
        op = r.choice(['post', 'feed', 'follow', 'unfollow'])
        a, b = r.sample(range(1, 6), 2)
        ops.append([op, a] if op == 'feed' else [op, a, i if op == 'post' else b])
    return (ops,)


def feed_model(ops):
    follows, posts, out = set(), [], []
    for op, user, *rest in ops:
        if op == 'post':
            posts.append((user, rest[0]))
        elif op == 'feed':
            out.append([t for u, t in reversed(posts) if u == user or (user, u) in follows][:10])
        elif op == 'follow':
            follows.add((user, rest[0]))
        else:
            follows.discard((user, rest[0]))
    return out


@exercise(78, 'Start with no posts or follows. Process up to 10000 operations. ["post", u, id] publishes a unique integer ID. ["follow", u, v] and ["unfollow", u, v] set or clear a subscription, including access to past posts. ["feed", u] reads the 10 newest IDs (or fewer) by u and currently followed users, newest first. Return one list per feed. Users 1..500, u and v distinct.',
          'How many posts per author could appear in a single feed?',
          [([['post', 1, 9], ['post', 2, 2], ['follow', 1, 2], ['feed', 1], ['unfollow', 1, 2], ['feed', 1]],)],
          feed_case, feed_model)
def twitter(ops):
    follows = defaultdict(set)
    posts = defaultdict(lambda: deque(maxlen=10))
    out = []
    for time, (op, u, *data) in enumerate(ops):
        if op == 'post':
            posts[u].append((time, data[0]))
        elif op == 'follow':
            follows[u].add(data[0])
        elif op == 'unfollow':
            follows[u].discard(data[0])
        else:
            newest = nlargest(10, (p for v in follows[u] | {u} for p in posts[v]))
            out.append([tweet for _, tweet in newest])
    return out


def median_model(ops):
    vals, out = [], []
    for op in ops:
        if op[0] == 'addNum':
            vals.append(op[1])
            vals.sort()
        else:
            n = len(vals)
            out.append((vals[n//2] + vals[(n-1)//2]) / 2)
    return out


def medians_ok(args, got, expected):
    return (isinstance(got, list) and len(got) == len(expected)
            and all(type(x) in (int, float) and x == y for x, y in zip(got, expected)))


@exercise(79, 'Process up to 50000 operations starting with no data. ["addNum", x] inserts an integer from -100000 to 100000. ["findMedian"] queries the current nonempty collection. Return only the medians in query order. For even counts average the two middle values.',
          'How could you keep both middle candidates accessible as the stream changes?',
          [([['addNum', 8], ['addNum', -1], ['findMedian'], ['addNum', 7], ['findMedian']],)],
          lambda r, b: ([op for x in ranked(r, b)[0][:25000] for op in (['addNum', x], ['findMedian'])],),
          median_model, check=medians_ok)
def medianFinder(ops):
    lo, hi, out = [], [], []
    for op in ops:
        if op[0] == 'addNum':
            heappush(lo, -op[1])
            heappush(hi, -heappop(lo))
            if len(hi) > len(lo):
                heappush(lo, -heappop(hi))
        else:
            out.append(-lo[0] if len(lo) > len(hi) else (hi[0]-lo[0])/2)
    return out


def cells(grid):
    return product(range(len(grid)), range(len(grid[0])))


def adjacent(i, j):
    return ((i-1, j), (i+1, j), (i, j-1), (i, j+1))


def grid_case(values):
    def generate(r, big):
        m, n = (100, 100) if big else (r.randint(1, 5), r.randint(1, 5))
        return ([r.choices(values, k=n) for _ in range(m)],)
    return generate


def reach(grid, start, can_step):
    seen = {start}
    while True:
        more = {(x, y) for i, j in seen for x, y in adjacent(i, j)
                if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and can_step(grid[i][j], grid[x][y])}
        if more <= seen:
            return seen
        seen.update(more)


def island_model(grid):
    return max((len(reach(grid, p, lambda a, b: b)) for p in cells(grid) if grid[p[0]][p[1]]), default=0)


@exercise(81, 'A rectangular grid has 1..100 rows and columns. Ones are land, zeros water. Return the largest number of land cells joined through shared sides, or zero for all water.',
          'When can you mark a cell so two neighbors never add it twice?',
          [([[1, 0, 1], [1, 1, 0]],)], grid_case([0, 1]), island_model)
def maxAreaOfIsland(grid):
    grid = [row[:] for row in grid]
    best = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if not grid[i][j]:
                continue
            stack = [(i, j)]
            area = 0
            while stack:
                x, y = stack.pop()
                if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and grid[x][y]:
                    grid[x][y] = 0
                    area += 1
                    stack.extend(((x-1, y), (x+1, y), (x, y-1), (x, y+1)))
            best = max(best, area)
    return best


def undirected(r, n):
    edges = {(r.randrange(i), i) for i in range(1, n)}
    for _ in range(n):
        edges.add(tuple(sorted(r.sample(range(n), 2))))
    return r.sample(sorted(edges), len(edges))


def clone_case(r, big):
    n = 100 if big else r.randint(3, 10)
    graph = [[] for _ in range(n)]
    for u, v in undirected(r, n):
        graph[u].append(v+1)
        graph[v].append(u+1)
    return (graph,)


@exercise(82, 'Return a deep copy of the connected undirected graph reachable from node 1, or None for an empty graph. Nodes have .val (unique labels 1..n) and .neighbors (a list of nodes). Copy each vertex once, allowing neighbors in any order, and share no nodes with the input. Examples encode neighbor labels in vertex order. 0..100 vertices, no loops or duplicate edges.',
          'What should be recorded before exploring a neighbor that could lead back here?',
          [([[2, 3], [1, 3], [1, 2]],)], clone_case, lambda graph: [sorted(row) for row in graph], edges=[([],), ([[]],)])
def cloneGraph(node):
    if node is None:
        return None
    copies = {node: Node(node.val, [])}
    queue = deque([node])
    while queue:
        u = queue.popleft()
        for v in u.neighbors:
            if v not in copies:
                copies[v] = Node(v.val, [])
                queue.append(v)
            copies[u].neighbors.append(copies[v])
    return copies[node]


INF = 2147483647


def spread_model(grid, fruit=False):
    a = [row[:] for row in grid]
    source, empty = (2, 1) if fruit else (0, INF)
    time = 0
    while True:
        frontier = [(i, j) for i, j in cells(a) if a[i][j] == empty and any(
            0 <= x < len(a) and 0 <= y < len(a[0]) and a[x][y] == source for x, y in adjacent(i, j))]
        if not frontier:
            break
        time += 1
        if not fruit:
            source = time
        for i, j in frontier:
            a[i][j] = source
    if fruit:
        return -1 if any(1 in row for row in a) else time
    return a


@exercise(83, 'Return the updated room map. Each 0 is a gate, -1 a wall, and 2147483647 an empty room. Replace each reachable room by the fewest side-adjacent steps to a gate. Leave walls, gates and unreachable rooms unchanged. Dimensions 1..100.',
          'Which cells already have their final distance before the first step?',
          [([[INF, -1, 0], [INF, INF, INF]],)], grid_case([INF, INF, INF, -1, 0]), spread_model,
          edges=[([[INF, -1, 0]],)])
def wallsAndGates(rooms):
    rooms = [row[:] for row in rooms]
    m, n = len(rooms), len(rooms[0])
    q = deque((i, j) for i in range(m) for j in range(n) if rooms[i][j] == 0)
    while q:
        i, j = q.popleft()
        for x, y in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
            if 0 <= x < m and 0 <= y < n and rooms[x][y] == 2147483647:
                rooms[x][y] = rooms[i][j]+1
                q.append((x, y))
    return rooms


@exercise(84, 'In a grid with dimensions 1..100, 0 means empty, 1 fresh and 2 rotten. Every minute each rotten orange spoils fresh oranges sharing a side with it. Return minutes until none are fresh, or -1 if impossible.',
          'How would you separate changes this minute from those next minute?',
          [([[1, 2, 0], [1, 1, 1]],)], grid_case([0, 1, 1, 2]),
          lambda grid: spread_model(grid, True), edges=[([[0]],), ([[1]],)])
def orangesRotting(grid):
    grid = [row[:] for row in grid]
    m, n = len(grid), len(grid[0])
    q = deque((i, j, 0) for i in range(m) for j in range(n) if grid[i][j] == 2)
    t = 0
    while q:
        i, j, t = q.popleft()
        for x, y in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
            if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                grid[x][y] = 2
                q.append((x, y, t+1))
    return -1 if any(1 in row for row in grid) else t


def water_model(grid):
    out = []
    for p in cells(grid):
        seen = reach(grid, p, lambda a, b: b <= a)
        if any(i*j == 0 for i, j in seen) and any(i == len(grid)-1 or j == len(grid[0])-1 for i, j in seen):
            out.append(list(p))
    return out


@exercise(85, 'The top and left shores face the Pacific, the bottom and right shores the Atlantic. Water can exit at a shore or move to a side neighbor of equal or lower height. Return every zero-based [row, column] that drains to both oceans, once each, in any order. Grid dimensions 1..100, heights 0..100000.',
          'If you start at a shore and trace paths backward, which neighbors are allowed?',
          [([[3, 2, 1], [4, 1, 0]],)], grid_case(range(8)), water_model, check=unordered)
def pacificAtlantic(heights):
    m, n = len(heights), len(heights[0])

    def inland(row, col):
        seen = {(row, j) for j in range(n)} | {(i, col) for i in range(m)}
        stack = list(seen)
        while stack:
            i, j = stack.pop()
            for x, y in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
                if (0 <= x < m and 0 <= y < n and (x, y) not in seen
                        and heights[x][y] >= heights[i][j]):
                    seen.add((x, y))
                    stack.append((x, y))
        return seen
    return [list(p) for p in sorted(inland(0, 0) & inland(m-1, n-1))]


def regions_model(grid):
    out = [row[:] for row in grid]
    for i, j in cells(grid):
        if grid[i][j] == 'O':
            seen = reach(grid, (i, j), lambda a, b: b == 'O')
            if all(0 < x < len(grid)-1 and 0 < y < len(grid[0])-1 for x, y in seen):
                out[i][j] = 'X'
    return out


@exercise(86, 'Return the board after flipping each O to X unless a path of side-adjacent Os connects it to any outer edge. Dimensions 1..100, cells are uppercase X or O.',
          'Which cells are safe to preserve without looking at their neighbors?',
          [([list('XXXX'), list('XOXX'), list('XXOX')],)], grid_case('XO'), regions_model)
def solve(board):
    board = [row[:] for row in board]
    m, n = len(board), len(board[0])
    stack = [(i, j) for i in range(m) for j in range(n) if i in (0, m-1) or j in (0, n-1)]
    while stack:
        i, j = stack.pop()
        if 0 <= i < m and 0 <= j < n and board[i][j] == 'O':
            board[i][j] = '*'
            stack.extend(((i-1, j), (i+1, j), (i, j-1), (i, j+1)))
    return [['O' if c == '*' else 'X' for c in row] for row in board]


def graph_case(r, big):
    n = 20000 if big else r.randint(3, 10)
    edges = undirected(r, n)
    return n, [list(edge) for edge in edges[:r.randint(0, len(edges))]]


def courses_case(r, big):
    n = 1000 if big else r.randint(3, 10)
    edges = [list(e) for e in undirected(r, n) if r.random() < .45][:999]
    if edges and r.randrange(2):
        edges.append(edges[0][::-1])
    return n, edges


def feasible(n, edges):
    needs = [set() for _ in range(n)]
    for u, v in edges:
        needs[u].add(v)
    for i in range(n):
        for s in needs:
            if i in s:
                s.update(needs[i])
    return all(i not in s for i, s in enumerate(needs))


@exercise(87, 'Courses are numbered 0 through numCourses-1. Each [a,b] requires b before a. Return whether all courses can be completed. 1..1000 courses, up to 1000 distinct pairs.',
          'How can completing one course unlock another?',
          [(3, [[1, 0], [2, 1]])], courses_case, feasible, edges=[(1, [[0, 0]]), (1, [])], module='gold/toposort')
def canFinish(numCourses, prerequisites):
    after = defaultdict(list)
    pending = [0]*numCourses
    for a, b in prerequisites:
        after[b].append(a)
        pending[a] += 1
    ready = [i for i in range(numCourses) if not pending[i]]
    for u in ready:
        for v in after[u]:
            pending[v] -= 1
            if not pending[v]:
                ready.append(v)
    return len(ready) == numCourses


def components(n, edges):
    labels = list(range(n))
    for u, v in edges:
        labels = [labels[u] if x == labels[v] else x for x in labels]
    return len(set(labels))


@exercise(89, 'Return whether the given undirected graph is a tree. Vertices are 0..n-1. 1 <= n <= 20000. At most 40000 distinct edges [u,v] without loops.',
          'How many edges can a connected graph have without a cycle?',
          [(4, [[1, 0], [1, 2], [1, 3]])], graph_case,
          lambda n, edges: len(edges) == n-1 and components(n, edges) == 1,
          edges=[(1, []), (4, [[0, 1], [0, 2], [1, 2]])])
def validTree(n, edges):
    if len(edges) != n-1:
        return False
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen, stack = {0}, [0]
    while stack:
        for v in adj[stack.pop()]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


@exercise(90, 'Count the connected components, including isolated vertices, in an undirected graph on vertices 0..n-1. 1 <= n <= 20000. At most 40000 distinct edges [u,v] without loops.',
          'What changes when an edge joins two previously separate groups?',
          [(5, [[1, 3], [0, 4], [3, 0]])], graph_case, components, edges=[(1, [])], module='gold/dsu')
def countComponents(n, edges):
    parent = list(range(n))

    def root(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        parent[root(u)] = root(v)
    return sum(i == p for i, p in enumerate(parent))


def redundant_case(r, big):
    n = 1000 if big else r.randint(3, 10)
    edges = {(r.randrange(1, i), i) for i in range(2, n+1)}
    while len(edges) < n:
        edges.add(tuple(sorted(r.sample(range(1, n+1), 2))))
    return ([list(e) for e in r.sample(sorted(edges), n)],)


def redundant_model(edges):
    for i in reversed(range(len(edges))):
        if components(len(edges)+1, edges[:i]+edges[i+1:]) == 2:
            return edges[i]


@exercise(91, 'An undirected tree on vertices 1..n received one extra edge. Given the n distinct edges [u,v] in arbitrary order, return the last edge in that order whose removal restores a tree. 3 <= n <= 1000 and u < v.',
          'What happens when both endpoints already share a representative?',
          [([[1, 3], [1, 2], [2, 3]],)], redundant_case, redundant_model, module='gold/dsu')
def findRedundantConnection(edges):
    parent = list(range(len(edges)+1))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        a, b = root(u), root(v)
        if a == b:
            return [u, v]
        parent[a] = b


def ladder_case(r, big):
    words = [''.join(t) for t in product('abcd', repeat=6 if big else 2)]
    a, b = r.sample(words, 2)
    return a, b, r.sample(words, r.randint(len(words)//2, len(words)))


def ladder_model(a, b, words):
    dist = {a: 1}
    q = [a]
    for u in q:
        for v in words:
            if v not in dist and sum(x != y for x, y in zip(u, v)) == 1:
                dist[v] = dist[u]+1
                q.append(v)
    return dist.get(b, 0)


@exercise(92, 'Change beginWord to endWord one letter at a time. Each new word including the last must occur in wordList. Return the smallest number of words along the path counting both endpoints, or 0 if impossible. Endpoints differ. Up to 5000 distinct lowercase English words, all the same length 1..10.',
          'Which words share a pattern when one position is hidden?',
          [('bat', 'dog', ['bag', 'bog', 'dog', 'log'])], ladder_case, ladder_model,
          module='gold/unweighted-shortest-paths')
def ladderLength(beginWord, endWord, wordList):
    groups = defaultdict(list)
    for w in wordList:
        for i in range(len(w)):
            groups[w[:i]+'*'+w[i+1:]].append(w)
    q, seen = deque([(beginWord, 1)]), {beginWord}
    while q:
        w, d = q.popleft()
        if w == endWord:
            return d
        for i in range(len(w)):
            for v in groups.pop(w[:i]+'*'+w[i+1:], []):
                if v not in seen:
                    seen.add(v)
                    q.append((v, d+1))
    return 0


def arcs(r, big):
    n = 100 if big else r.randint(2, 8)
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    return n, [[i, j, r.randint(1, 100)] for i, j in r.sample(pairs, 4000 if big else r.randint(0, len(pairs)//2))]


def delay_case(r, big):
    n, edges = arcs(r, big)
    return [[i+1, j+1, w] for i, j, w in edges] or [[1, 2, 0]], n, r.randint(1, n)


def delay_model(times, n, k):
    d = [float('inf')] * (n+1)
    d[k] = 0
    for _ in range(n-1):
        for u, v, w in times:
            d[v] = min(d[v], d[u]+w)
    return -1 if float('inf') in d[1:] else max(d[1:])


@exercise(93, 'A signal starts at node k at time zero and spreads immediately along all directed links. A link [u,v,w] takes w units from u to v. Return the first time all nodes have received the signal, or -1 if unreachable. Nodes 1..n, 1 <= n <= 100, up to 6000 links, 0 <= w <= 100.',
          'Which arrival time can you finalize next?',
          [([[2, 1, 7], [2, 3, 4], [3, 1, 1]], 3, 2)], delay_case, delay_model,
          edges=[([], 1, 1)], module='gold/shortest-paths')
def networkDelayTime(times, n, k):
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))
    heap, seen = [(0, k)], set()
    while heap:
        t, u = heappop(heap)
        if u in seen:
            continue
        seen.add(u)
        if len(seen) == n:
            return t
        for v, w in graph[u]:
            if v not in seen:
                heappush(heap, (t+w, v))
    return -1


def itinerary_case(r, big):
    path = ['JFK']
    for _ in range(300 if big else r.randint(1, 7)):
        path.append(r.choice(sorted({'JFK', 'BOS', 'ORD', 'DEN'} - {path[-1]})))
    tickets = [[a, b] for a, b in zip(path, path[1:])]
    r.shuffle(tickets)
    return (tickets,)


def itinerary_model(tickets):
    def visit(u, left):
        if not left:
            return [u]
        for i, (a, b) in enumerate(left):
            if a == u:
                tail = visit(b, left[:i]+left[i+1:])
                if tail:
                    return [u] + tail
    return visit('JFK', sorted(tickets))


@exercise(94, 'Start at JFK and use every directed ticket [from,to] exactly once. Return the lexicographically smallest valid airport sequence, including the start. A solution exists. There are 1..300 tickets, possibly repeated. Airport codes have three uppercase English letters.',
          'If a stop has no departures left, where must it fall in the remaining itinerary?',
          [([['JFK', 'BOS'], ['JFK', 'SEA'], ['SEA', 'JFK']],)], itinerary_case, itinerary_model)
def findItinerary(tickets):
    adj = defaultdict(list)
    for u, v in sorted(tickets, reverse=True):
        adj[u].append(v)
    stack, route = ['JFK'], []
    while stack:
        if adj[stack[-1]]:
            stack.append(adj[stack[-1]].pop())
        else:
            route.append(stack.pop())
    return route[::-1]


def point_case(r, big):
    n = 800 if big else r.randint(1, 10)
    return ([[x, r.randint(-10000, 10000)] for x in r.sample(range(-10000, 10001), n)],)


def points_model(points):
    labels = list(range(len(points)))
    edges = [(sum(abs(x-y) for x, y in zip(points[i], points[j])), i, j)
             for i, j in combinations(labels, 2)]
    cost = 0
    for w, u, v in sorted(edges):
        if labels[u] != labels[v]:
            cost += w
            labels = [labels[u] if x == labels[v] else x for x in labels]
    return cost


@exercise(95, 'Connect all points into one network. Joining two points costs the sum of absolute coordinate differences. Return the least total cost. There are 1..1000 distinct [x,y] pairs with integer coordinates between -1000000 and 1000000.',
          'What is the cheapest way to attach each remaining point to the connected set?',
          [([[0, 0], [0, 3], [1, 2]],)], point_case, points_model, module='gold/mst')
def minCostConnectPoints(points):
    best = {i: float('inf') for i in range(len(points))}
    best[0] = cost = 0
    while best:
        u = min(best, key=best.get)
        cost += best.pop(u)
        x, y = points[u]
        for v in best:
            a, b = points[v]
            best[v] = min(best[v], abs(a-x)+abs(b-y))
    return cost


def swim_case(r, big):
    n = 50 if big else r.randint(1, 5)
    a = r.sample(range(n*n), n*n)
    return ([a[i:i+n] for i in range(0, n*n, n)],)


def swim_model(grid):
    last = len(grid)-1
    return next(t for t in range(grid[0][0], len(grid)**2)
                if (last, last) in reach(grid, (0, 0), lambda a, b: b <= t))


@exercise(96, 'At time t you can travel instantly between side-adjacent cells whose elevations are both at most t. Find the earliest time you can travel from top left to bottom right. The n by n grid contains each integer from 0 through n squared minus one exactly once. 1 <= n <= 50.',
          'How does adding one more cell affect the highest elevation on a path?',
          [([[1, 3], [2, 0]],)], swim_case, swim_model, module='gold/shortest-paths')
def swimInWater(grid):
    n = len(grid)
    heap = [(grid[0][0], 0, 0)]
    seen = {(0, 0)}
    while heap:
        t, i, j = heappop(heap)
        if i == j == n-1:
            return t
        for x, y in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
            if 0 <= x < n and 0 <= y < n and (x, y) not in seen:
                seen.add((x, y))
                heappush(heap, (max(t, grid[x][y]), x, y))


def alphabet_case(r, big):
    words = [word(r, r.randint(1, 12 if big else 4)) for _ in range(100 if big else r.randint(1, 9))]
    if r.randrange(2):
        order = r.sample('abcd', 4)
        words.sort(key=lambda w: list(map(order.index, w)))
    return (words,)


def ordered(words, alphabet):
    if type(alphabet) is not str or sorted(alphabet) != sorted(set(''.join(words))):
        return False
    return sorted(words, key=lambda w: list(map(alphabet.index, w))) == words


def alphabet_model(words):
    from itertools import permutations
    return next((''.join(p) for p in permutations(sorted(set(''.join(words)))) if ordered(words, ''.join(p))), '')


def valid_alphabet(args, got, expected):
    return ordered(args[0], got) if expected else got == ''


@exercise(97, 'A dictionary claims its words are sorted according to an unknown alphabet. Return any string listing all observed letters exactly once in a compatible order, or the empty string if impossible. A proper prefix always comes first. There are 1..100 words of 1..100 lowercase English letters each.',
          'Which character pair in two adjacent words determines their relative order?',
          [(['ka', 'kb', 'bb'],)], alphabet_case, alphabet_model,
          edges=[(['xy', 'x'],), (['a', 'b', 'a'],), (['aba', 'aba'],)],
          check=valid_alphabet, module='gold/toposort')
def alienOrder(words):
    after = defaultdict(list)
    count = {c: 0 for w in words for c in w}
    for a, b in zip(words, words[1:]):
        for x, y in zip(a, b):
            if x != y:
                after[x].append(y)
                count[y] += 1
                break
        else:
            if len(a) > len(b):
                return ''
    ready = [c for c in count if count[c] == 0]
    for c in ready:
        for other in after[c]:
            count[other] -= 1
            if count[other] == 0:
                ready.append(other)
    return ''.join(ready) if len(ready) == len(count) else ''


def flight_case(r, big):
    n, edges = arcs(r, big)
    a, b = r.sample(range(n), 2)
    return n, edges, a, b, r.randrange(n)


def flight_model(n, flights, src, dst, k):
    @lru_cache(None)
    def price(u, left):
        if u == dst:
            return 0
        if left == 0:
            return float('inf')
        return min((w + price(v, left-1) for a, v, w in flights if a == u), default=float('inf'))
    cost = price(src, k+1)
    return -1 if cost == float('inf') else cost


@exercise(98, 'Return the lowest fare from src to dst with at most k intermediate stops, or -1 if no route qualifies. Airports are 0..n-1. A flight [u,v,w] goes from u to v and costs w. 2 <= n <= 100, src differs from dst, 0 <= k < n, 1 <= w <= 10000. Each directed pair occurs at most once.',
          'Which previous fares may you read when adding exactly one more flight?',
          [(3, [[0, 1, 8], [1, 2, 7], [0, 2, 20]], 0, 2, 0)], flight_case, flight_model,
          module='gold/shortest-paths')
def findCheapestPrice(n, flights, src, dst, k):
    cost = [float('inf')] * n
    cost[src] = 0
    for _ in range(k+1):
        updated = cost.copy()
        for u, v, w in flights:
            updated[v] = min(updated[v], cost[u]+w)
        cost = updated
    return -1 if cost[dst] == float('inf') else cost[dst]
