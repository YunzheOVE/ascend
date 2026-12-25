"""Linked lists and binary trees. Adapters live in nodes.py."""
from collections import deque
from .base import exercise
from .nodes import ListNode, Node, TreeNode


def values(r, big, minimum=0):
    return [r.randint(-50, 50) for _ in range(4000 if big else r.randint(minimum, 12))]


LIST = " ListNode has val and next. Examples show values in order, [] means None. Relink the existing nodes. Up to 10000 nodes."


@exercise(28, "Reverse the links of head and return the new head." + LIST,
          "Where will the rest of the chain be after you change next?",
          [([7, 2, 9],)], lambda r,b: (values(r,b),), lambda a: a[::-1], [([],), ([1],)])
def reverseList(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev


@exercise(29, "Merge two nondecreasing chains into one sorted chain and return its head." + LIST,
          "Which head can you safely attach first?", [([1,5,6], [2,2,7])],
          lambda r,b: (sorted(values(r,b)), sorted(values(r,b))),
          lambda a,b: sorted(a+b), [([],[]), ([],[4])])
def mergeTwoLists(list1, list2):
    tail = dummy = ListNode()
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next, list1 = list1, list1.next
        else:
            tail.next, list2 = list2, list2.next
        tail = tail.next
    tail.next = list1 or list2
    return dummy.next


def cycle(r,b):
    a = values(r,b)
    return a, r.randrange(-1,len(a)) if r.choice([0,1]) else -1


@exercise(30, "Can walking next links from head visit a ListNode twice? Return a boolean using constant extra space. "
          "Input lines are up to 10000 node values and a zero-based tail destination (-1 for no cycle). Only head is passed.",
          "How does the distance between two walkers change on a loop?", [([7,4,1], 0)],
          cycle, lambda a,pos: pos >= 0, [([], -1), ([5],0), ([1],-1)], module="silver/func-graphs")
def hasCycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False


def weave(a):
    return [a[i//2 if i%2 == 0 else -1-i//2] for i in range(len(a))]


@exercise(31, "Rewire head in place, alternating first, last, second, second-last and so on. Return nothing." + LIST,
          "Can you make the second half easy to walk backwards?", [([9,7,5,3,1],)],
          lambda r,b:(values(r,b,1),), weave, [([3],), ([2,4],)])
def reorderList(head):
    if not head:
        return
    slow = fast = head
    while fast.next and fast.next.next:
        slow, fast = slow.next, fast.next.next
    curr, slow.next = slow.next, None
    prev = None
    while curr:
        curr.next, prev, curr = prev, curr, curr.next
    while prev:
        head.next, prev.next, head, prev = prev, head.next, head.next, prev.next


def removal(r,b):
    a = values(r,b,1)
    return a, r.randint(1,len(a))


@exercise(32, "Remove the nth node from the end (1 means last, n never exceeds length). Return the head." + LIST,
          "How far apart should two walkers stay?", [([9,3,6,7],3)], removal,
          lambda a,n: a[:len(a)-n]+a[len(a)-n+1:], [([4],1), ([3,2],2)])
def removeNthFromEnd(head,n):
    slow = fast = dummy = ListNode(0,head)
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow, fast = slow.next, fast.next
    slow.next = slow.next.next
    return dummy.next


def random_chain(r,b):
    a = values(r,b)
    return ([[v, r.choice([None,r.randrange(len(a))])] for v in a],)


@exercise(33, "Copy every Node in a chain including its next and random pointers. Return the new head. "
          "Each of up to 10000 rows is [val, zero-based random target or null]. Node(val) creates a fresh node.",
          "How can you look up the copy of a forward target?", [([[7,1],[8,None],[4,0]],)],
          random_chain, lambda rows: rows, [([],), ([[3,0]],)], module="bronze/intro-sets")
def copyRandomList(head):
    copies = {None: None}
    node = head
    while node:
        copies[node] = Node(node.val)
        node = node.next
    node = head
    while node:
        copy = copies[node]
        copy.next = copies[node.next]
        copy.random = copies[node.random]
        node = node.next
    return copies[head]


def digits(r,b):
    return [r.randrange(10) for _ in range(99 if b else r.randrange(8))] + [r.randint(1,9)]


def add_digits(a,b):
    def number(d):
        return int(''.join(map(str,d[::-1])))
    return list(map(int,str(number(a)+number(b))[::-1]))


@exercise(34, "Two nonnegative integers have 1 to 100 decimal digits each, stored units first in ListNode chains "
          "(val, next). Return their sum in the same form. No redundant leading zeros. Work one digit at a time.",
          "What information must cross a column boundary?", [([8,7],[4,2])],
          lambda r,b:(digits(r,b),digits(r,b)), add_digits, [([0],[0]), ([9,9],[1])])
def addTwoNumbers(l1,l2):
    dummy = tail = ListNode()
    carry = 0
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        carry, digit = divmod(total,10)
        tail.next = ListNode(digit)
        tail = tail.next
    return dummy.next


def duplicate(r,b):
    n = 50000 if b else r.randint(1,15)
    a = list(range(1,n+1))+[r.randint(1,n)]
    r.shuffle(a)
    return a,


@exercise(35, "In n+1 integers between 1 and n inclusive, exactly one value occurs multiple times. "
          "Find it without editing the array or using extra storage proportional to n (1 to 100000).",
          "What happens if each array value points to the next index?", [([2,4,1,3,2],)], duplicate,
          lambda a: next(x for x in a if a.count(x)>1), [([1,1],), ([3,3,3,3],)], module="silver/func-graphs")
def findDuplicate(nums):
    slow = fast = 0
    while True:
        slow, fast = nums[slow], nums[nums[fast]]
        if slow == fast:
            break
    slow = 0
    while slow != fast:
        slow, fast = nums[slow], nums[fast]
    return slow


@exercise(37, "Merge a list of nondecreasing chains. Return one sorted head. At most 1000 chains." + LIST,
          "How can you keep only one candidate from each chain?", [([[1,4],[],[2,5],[3]],)],
          lambda r,b: ([sorted(values(r,False)) for _ in range(700 if b else r.randrange(8))],),
          lambda a: sorted(x for row in a for x in row), [([],), ([[],[]],)], module="silver/priority-queues")
def mergeKLists(lists):
    import heapq
    heap = [(node.val,i,node) for i,node in enumerate(lists) if node]
    heapq.heapify(heap)
    tail = dummy = ListNode()
    while heap:
        _,i,node = heapq.heappop(heap)
        tail.next = tail = node
        if node.next:
            heapq.heappush(heap,(node.next.val,i,node.next))
    return dummy.next


def blocks(a,k):
    result = []
    for i in range(0,len(a),k):
        part = a[i:i+k]
        result.extend(part[::-1] if len(part)==k else part)
    return result


@exercise(38, "Reverse each complete block of k consecutive nodes, leaving a short final block unchanged. "
          "Return the resulting head. 1 <= k <= length." + LIST, "How will you check for a full block before rewiring?",
          [([5,3,7,4,8],2)], removal, blocks, [([1],1), ([1,2,3],3)])
def reverseKGroup(head,k):
    before = dummy = ListNode(0,head)
    while True:
        end = before
        for _ in range(k):
            end = end.next
            if not end:
                return dummy.next
        after = prev = end.next
        start = node = before.next
        while node is not after:
            node.next, prev, node = prev, node, node.next
        before.next, before = end, start

TREE = (" TreeNode has val, left and right. Input uses level order with null gaps, skipping children "
        "of missing nodes. [] means empty. At most 10000 nodes with integer values between -100000 and 100000.")


def shape(r,b,minimum=0):
    n = 3000 if b else r.randint(minimum,14)
    if not n:
        return []
    a = [r.randint(-20,20)]
    slots = 2
    for _ in range(n-1):
        if slots>1 and r.random()<0.35:
            a.append(None)
            slots -= 1
        a.append(r.randint(-20,20))
        slots += 1
    return a


def one(r,b):
    return shape(r,b),


def paths(a):
    """Independent small oracle: each value indexed by its string of left/right turns."""
    q = deque([""])
    out = {}
    for v in a:
        key = q.popleft()
        if v is not None:
            out[key] = v
            q.extend((key+"L",key+"R"))
    return out


def flatten(d):
    q = deque([""])
    a = []
    while q:
        k = q.popleft()
        a.append(d.get(k))
        if k in d:
            q.extend((k+"L",k+"R"))
    while a and a[-1] is None:
        a.pop()
    return a


def mirror(a):
    return flatten({k.translate(str.maketrans("LR","RL")): v for k,v in paths(a).items()})


EDGE = [([],), ([0],), ([1,None,2,None,3],)]


@exercise(45, "Return the mirror image of root by swapping every left and right subtree."+TREE,
          "Which two subtrees exchange places at this call?", [([5,1,9,None,3],)], one, mirror, EDGE)
def invertTree(root):
    stack = [root]
    while stack:
        node = stack.pop()
        if node:
            node.left,node.right = node.right,node.left
            stack.extend([node.left,node.right])
    return root


@exercise(46, "Count nodes on the longest root-to-leaf path. An empty tree has depth zero."+TREE,
          "What depth should an absent child report?", [([8,2,4,None,5],)], one,
          lambda a:max((len(k)+1 for k in paths(a)),default=0), EDGE)
def maxDepth(root):
    def depth(node):
        if not node:
            return 0
        return 1+max(depth(node.left),depth(node.right))
    return depth(root)


def routes(d):
    for a in d:
        for b in d:
            k = 0
            while k < min(len(a),len(b)) and a[k]==b[k]:
                k += 1
            yield [d[a[:i]] for i in range(len(a),k,-1)] + [d[b[:i]] for i in range(k,len(b)+1)]


@exercise(47, "Return the greatest number of edges on any simple path, or zero if there is no edge."+TREE,
          "Which part of a path can extend to the parent?", [([7,2,None,1,4,3,None,None,5],)], one,
          lambda a:max((len(row)-1 for row in routes(paths(a))),default=0), EDGE)
def diameterOfBinaryTree(root):
    best = 0
    def height(node):
        nonlocal best
        if not node:
            return 0
        l,r = height(node.left), height(node.right)
        best = max(best,l+r)
        return 1+max(l,r)
    height(root)
    return best


def balanced(a):
    keys = paths(a)
    def height(prefix):
        return max((len(k)-len(prefix)+1 for k in keys if k.startswith(prefix)), default=0)
    return all(abs(height(k+"L")-height(k+"R"))<=1 for k in keys)


@exercise(48, "At every node, do the heights of its two child subtrees differ by at most one?"+TREE,
          "How can one return value communicate an invalid subtree?", [([3,2,None,1],)], one, balanced, EDGE)
def isBalanced(root):
    def height(node):
        if not node:
            return 0
        l,r = height(node.left),height(node.right)
        if min(l,r)<0 or abs(l-r)>1:
            return -1
        return max(l,r)+1
    return height(root)>=0


def pair(r,b):
    a = shape(r,b)
    return a, a[:] if r.choice([True,False]) else shape(r,b)


@exercise(49, "Do both trees have identical structure and values?"+TREE, "What if only one root exists?",
          [([2,1],[2,None,1])], pair, lambda a,b: paths(a)==paths(b), [([],[]), ([],[1])])
def isSameTree(p,q):
    pairs = [(p,q)]
    while pairs:
        a,b = pairs.pop()
        if not a or not b:
            if a is not b:
                return False
        elif a.val != b.val:
            return False
        else:
            pairs.extend([(a.left,b.left),(a.right,b.right)])
    return True


def subtree(a,b):
    d = paths(a)
    return not b or any({k[len(s):]:v for k,v in d.items() if k.startswith(s)} == paths(b) for s in d)


@exercise(50, "Does some node in root have a complete subtree matching subRoot exactly? An empty pattern always matches."+TREE,
          "How is searching for the start different from checking equality?", [([4,3,8,1],[3,1])], pair,
          subtree, [([1,1,1],[1,1]),([2],[2]),([],[])])
def isSubtree(root,subRoot):
    def same(a,b):
        if not a or not b:
            return a is b
        return a.val == b.val and same(a.left,b.left) and same(a.right,b.right)
    stack = [root]
    while stack:
        node = stack.pop()
        if node:
            if same(node,subRoot):
                return True
            stack.extend([node.left,node.right])
    return subRoot is None


def bst(r,b,minimum=1):
    a = shape(r,b,minimum)
    d = paths(a)
    keys = sorted(d,key=lambda s:s+"M")
    return flatten(dict(zip(keys,sorted(r.sample(range(-10000,10001),len(d))))))


def ancestors(r,b):
    a = bst(r,b,2)
    return a,*r.sample([v for v in a if v is not None],2)


def shared(a,x,y):
    d = paths(a)
    rev = {v:k for k,v in d.items()}
    return d[max((k for k in d if rev[x].startswith(k) and rev[y].startswith(k)),key=len)]


@exercise(51, "Find the lowest common ancestor in a strict binary search tree. Return the node. "
          "p and q are distinct existing nodes supplied by value. A node counts as its own ancestor."+TREE,
          "When must both targets lie on the same side?", [([6,3,8,1,4],1,4)], ancestors, shared, [([1,None,2],1,2)])
def lowestCommonAncestor(root,p,q):
    while root:
        if max(p.val,q.val)<root.val:
            root = root.left
        elif min(p.val,q.val)>root.val:
            root = root.right
        else:
            return root


def rows(a):
    d = paths(a)
    return [[d[k] for k in sorted(d) if len(k)==i] for i in sorted(set(map(len,d)))]


@exercise(52, "List values grouped by depth, starting at the root and moving left to right within each level."+TREE,
          "How many queued nodes belong to this level?", [([4,1,5,None,3],)], one, rows, EDGE)
def levelOrder(root):
    result = []
    current = [root] if root else []
    while current:
        result.append([n.val for n in current])
        current = [x for n in current for x in (n.left,n.right) if x]
    return result


@exercise(53, "Return the rightmost visible value at each depth, top down."+TREE,
          "If you visit right before left, when do you record a depth?", [([5,2,3,6],)], one,
          lambda a:[row[-1] for row in rows(a)], EDGE)
def rightSideView(root):
    view = []
    stack = [(root,0)]
    while stack:
        node,d = stack.pop()
        if node:
            if d == len(view):
                view.append(node.val)
            stack.extend([(node.left,d+1),(node.right,d+1)])
    return view


def good(a):
    d = paths(a)
    return sum(all(d[k[:i]]<=v for i in range(len(k))) for k,v in d.items())


@exercise(54, "Count nodes whose value is at least every value on their path from the root. Include ties."+TREE,
          "What single number summarizes a path so far?", [([2,2,1,4,None,5],)], one, good, EDGE)
def goodNodes(root):
    stack = [(root,float('-inf'))]
    total = 0
    while stack:
        n,m = stack.pop()
        if n:
            total += n.val >= m
            stack.extend([(n.left,max(m,n.val)),(n.right,max(m,n.val))])
    return total


def valid(a):
    d = paths(a)
    return all((v < d[k[:i]] if side=="L" else v > d[k[:i]]) for k,v in d.items() for i,side in enumerate(k))


@exercise(55, "Is every left descendant strictly smaller and every right descendant strictly larger than its ancestor?"+TREE,
          "Which bounds are inherited from grandparents?", [([5,1,9,None,None,4,11],)],
          lambda r,b:(bst(r,b) if r.choice([0,1]) else shape(r,b),), valid, EDGE+[([1,1],)])
def isValidBST(root):
    stack = [(root,float('-inf'),float('inf'))]
    while stack:
        n,lo,hi = stack.pop()
        if n:
            if not lo<n.val<hi:
                return False
            stack.extend([(n.left,lo,n.val),(n.right,n.val,hi)])
    return True


def rank_case(r,b):
    a = bst(r,b)
    return a,r.randint(1,sum(x is not None for x in a))


@exercise(56, "Return the kth smallest value in a strict binary search tree. k is a valid one-based rank."+TREE,
          "Which traversal visits sorted values?", [([6,2,7,None,4],2)], rank_case,
          lambda a,k:sorted(paths(a).values())[k-1], [([1],1)])
def kthSmallest(root,k):
    stack = []
    while root or stack:
        while root:
            stack.append(root)
            root = root.left
        root = stack.pop()
        k -= 1
        if k == 0:
            return root.val
        root = root.right

def traversals(r,b):
    d = paths(shape(r,b))
    for k,v in zip(d,r.sample(range(-10000,10001),len(d))):
        d[k] = v
    return [d[k] for k in sorted(d)], [d[k] for k in sorted(d,key=lambda s:s+"M")]


def rebuild(pre,ino):
    result = {}
    def visit(a,b,key):
        if a:
            result[key] = a[0]
            i = b.index(a[0])
            visit(a[1:i+1],b[:i],key+"L")
            visit(a[i+1:],b[i+1:],key+"R")
    visit(pre,ino,"")
    return flatten(result)


@exercise(57, "Given consistent preorder and inorder sequences with distinct values, construct and return the tree."+TREE,
          "Where do the left and right subtrees split in the inorder sequence?",
          [([5,1,3,7],[1,3,5,7])], traversals, rebuild, [([],[]),([1],[1])])
def buildTree(preorder,inorder):
    pos = {v:i for i,v in enumerate(inorder)}
    items = iter(preorder)
    def build(lo,hi):
        if lo>=hi:
            return None
        v = next(items)
        return TreeNode(v,build(lo,pos[v]),build(pos[v]+1,hi))
    return build(0,len(inorder))


@exercise(58, "Return the maximum sum along a nonempty simple path in a nonempty tree. "
          "The endpoints can be anywhere, including the same node."+TREE,
          "When is it better to ignore a child contribution?", [([-1,2,6,None,None,3,5],)],
          lambda r,b:(shape(r,b,1),), lambda a:max(map(sum,routes(paths(a)))), [([-5],),([-4,-9,-2],)], module="gold/dp-trees")
def maxPathSum(root):
    best = root.val
    def gain(node):
        nonlocal best
        if not node:
            return 0
        a,b = max(0,gain(node.left)),max(0,gain(node.right))
        best = max(best,a+node.val+b)
        return node.val+max(a,b)
    gain(root)
    return best


class Codec:
    def serialize(self,root):
        parts = []
        def visit(node):
            if node is None:
                parts.append("#")
                return
            parts.append(str(node.val))
            visit(node.left)
            visit(node.right)
        visit(root)
        return ",".join(parts)

    def deserialize(self,data):
        parts = iter(data.split(","))
        def read():
            token = next(parts)
            if token == "#":
                return None
            return TreeNode(int(token),read(),read())
        return read()


@exercise(59, "Implement serialize(root) returning a string and deserialize(data) returning a tree. "
          "Use your own format. The judge decodes on a fresh Solution and compares the reconstructed tree."+TREE,
          "How will you distinguish absent left and right children?", [([3,None,-2,3],)], one,
          lambda a:flatten(paths(a)), EDGE)
def serialize(root):
    return Codec().serialize(root)
