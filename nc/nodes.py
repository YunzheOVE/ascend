"""JSON boundary for pointer exercises, shared by the judge and reference tests."""
from collections import deque


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = [] if neighbors is None else neighbors
        self.next = self.random = None


def linked(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def chain(head):
    seen = set()
    result = []
    while head is not None:
        if head in seen:
            raise ValueError("Unexpected cycle in returned list")
        seen.add(head)
        result.append(head)
        head = head.next
    return result


def tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    rest = iter(values[1:])
    while queue:
        node = queue.popleft()
        for side in ("left", "right"):
            v = next(rest, None)
            if v is not None:
                child = TreeNode(v)
                setattr(node, side, child)
                queue.append(child)
    return root


def levels(root):
    queue = deque([root])
    seen, out = set(), []
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        if node in seen:
            raise ValueError("Repeated node in returned tree")
        seen.add(node)
        out.append(node.val)
        queue.extend((node.left, node.right))
    while out and out[-1] is None:
        out.pop()
    return out


def clone_graph(fn, rows):
    nodes = [Node(i+1) for i in range(len(rows))]
    for node, row in zip(nodes, rows):
        node.neighbors = [nodes[i-1] for i in row]
    first = fn(nodes[0] if nodes else None)
    if first is None:
        return []
    if first.val != 1:
        raise ValueError("Expected clone of node 1")
    originals = set(nodes)
    pending, output = [first], {}
    while pending:
        node = pending.pop()
        if node in originals:
            raise ValueError("Clone reuses an input node")
        if node.val in output:
            if output[node.val] is not node:
                raise ValueError("Duplicate graph vertex")
            continue
        output[node.val] = node
        pending.extend(node.neighbors)
    return [sorted(n.val for n in output[i].neighbors) for i in range(1, len(output)+1)]


def invoke(number, fn, args):
    if number == 82:
        return clone_graph(fn, args[0])
    if number == 33:
        nodes = [Node(v) for v, _ in args[0]]
        for i, (_, r) in enumerate(args[0]):
            nodes[i].next = nodes[i+1] if i+1 < len(nodes) else None
            nodes[i].random = nodes[r] if r is not None else None
        copied = chain(fn(nodes[0] if nodes else None))
        if set(nodes).intersection(copied):
            raise ValueError("Return a deep copy")
        index = {n: i for i, n in enumerate(copied)}
        index[None] = None
        return [[n.val, index[n.random]] for n in copied]
    if number == 30:
        head = linked(args[0])
        if args[1] >= 0:
            nodes = chain(head)
            nodes[-1].next = nodes[args[1]]
        return fn(head)
    if number in (28, 29, 31, 32, 34, 37, 38):
        if number == 37:
            inputs = [[linked(row) for row in args[0]]]
            original = {n for h in inputs[0] for n in chain(h)}
        else:
            inputs = [linked(v) if isinstance(v, list) else v for v in args]
            original = {n for h in inputs if isinstance(h, ListNode) for n in chain(h)}
        result = fn(*inputs)
        output = chain(inputs[0] if number == 31 else result)
        if number != 34 and not set(output).issubset(original):
            raise ValueError("Relink the original nodes")
        return [n.val for n in output]
    if number and 45 <= number <= 59:
        if number == 57:
            return levels(fn(*args))
        root = tree(args[0])
        if number == 51:
            def locate(v):
                cur = root
                while cur.val != v:
                    cur = cur.left if v < cur.val else cur.right
                return cur
            return fn(root, locate(args[1]), locate(args[2])).val
        if number in (49, 50):
            return fn(root, tree(args[1]))
        result = fn(root, *args[1:])
        if number == 59:
            if not isinstance(result, str):
                raise TypeError("serialize must return a string")
            return levels(type(fn.__self__)().deserialize(result))
        return levels(result) if number == 45 else result
    return fn(*args)
