# Ascend interview curriculum

344 local problems · 82 Core · 143 Reinforcement · 119 Extra

The original four-week plan remains available alongside this sequence. Core introduces a reusable decision. Reinforcement practices a variation or easier bridge. Extra keeps specialized techniques available. Mixed interviews reuse IDs without adding credit.

The [NeetCode collection](docs/problem-audit.md) maps 150 references to 145 new exercises and five existing ones.

## Local selection

Edit [local.tsv](curriculum/local.tsv) and run `py -3.13 audit_curriculum.py`. Keep prerequisites earlier in the file. Use `--check` to detect stale documents. Start Ascend on port 8000 to use the local links.

## Core

### 1. Arrays & Hashing (13)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Distinct Numbers | [DistinctNumbers](http://localhost:8000/#/p/DistinctNumbers) | [Set membership](https://usaco.guide/bronze/intro-sets) | - | Recognize when one record per value is enough.
Valid Anagram | [NCIsAnagram](http://localhost:8000/#/p/NCIsAnagram) | [Frequency counting](https://usaco.guide/bronze/intro-sets) | - | Count symbols to compare strings independently of order.
Key-Value Store | [AssociativeArray](http://localhost:8000/#/p/AssociativeArray) | [Hash maps](https://usaco.guide/bronze/intro-sets) | - | Separate key lookup from updating a stored value.
Two Sum | [NCTwoIntegerSum](http://localhost:8000/#/p/NCTwoIntegerSum) | [Complement lookup](https://usaco.guide/bronze/intro-sets) | - | Find the complement before storing the current index.
Group Anagrams | [NCAnagramGroups](http://localhost:8000/#/p/NCAnagramGroups) | [Canonical keys](https://usaco.guide/bronze/intro-sets) | NCIsAnagram | Turn an entire group into one dictionary key.
Range Sums | [RangeSums](http://localhost:8000/#/p/RangeSums) | [Prefix sums](https://usaco.guide/silver/prefix-sums) | - | Subtract two cumulative totals to answer a range query.
Balanced Ledger Windows | [CountSubarrays](http://localhost:8000/#/p/CountSubarrays) | [Prefix frequencies](https://usaco.guide/silver/more-prefix-sums) | RangeSums,AssociativeArray | Count all earlier prefixes that complete the target even with negatives.
Best Streak | [BestStreak](http://localhost:8000/#/p/BestStreak) | [Maximum subarray](https://usaco.guide/silver/more-prefix-sums) | - | Decide whether to extend a run or restart at the current value.
Venue Attendance | [Attendance](http://localhost:8000/#/p/Attendance) | [Difference array](https://usaco.guide/silver/more-prefix-sums) | RangeSums | Record changes at interval boundaries and reconstruct the totals once.
Product of Array Except Self | [NCProductsOfArrayDiscludingSelf](http://localhost:8000/#/p/NCProductsOfArrayDiscludingSelf) | [Prefix and suffix products](https://usaco.guide/bronze/intro-sets) | - | Combine prefix and suffix products without division.
Longest Consecutive Sequence | [NCLongestConsecutiveSequence](http://localhost:8000/#/p/NCLongestConsecutiveSequence) | [Set membership](https://usaco.guide/bronze/intro-sets) | - | Find where a consecutive run starts to avoid repeated work.
Single Number | [NCSingleNumber](http://localhost:8000/#/p/NCSingleNumber) | [XOR cancellation](https://usaco.guide/silver/intro-bitwise) | - | Use XOR cancellation to isolate one unmatched value.
Spiral Matrix | [NCSpiralMatrix](http://localhost:8000/#/p/NCSpiralMatrix) | [Boundary traversal](https://usaco.guide/bronze/simulation) | - | Shrink four boundaries without visiting a cell twice.

### 2. Two Pointers, Sliding Window & Binary Search (15)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Gondola Rides | [FerrisWheel](http://localhost:8000/#/p/FerrisWheel) | [Opposing pointers](https://usaco.guide/silver/two-pointers) | - | Decide when the heaviest remaining passenger must ride alone.
Reading Marathon | [ReadingMarathon](http://localhost:8000/#/p/ReadingMarathon) | [Variable window](https://usaco.guide/silver/two-pointers) | - | Explain why positive costs let the left boundary advance safely.
Playlist Variety | [GenreStretch](http://localhost:8000/#/p/GenreStretch) | [Window frequencies](https://usaco.guide/gold/sliding-window) | ReadingMarathon,AssociativeArray | Shrink until the distinct-value count is valid again.
Binary Search | [NCBinarySearch](http://localhost:8000/#/p/NCBinarySearch) | [Exact search](https://usaco.guide/silver/binary-search-sorted-array) | - | Maintain a search interval that still contains every possible answer.
Lamp Posts | [LampPosts](http://localhost:8000/#/p/LampPosts) | [Binary search bounds](https://usaco.guide/silver/binary-search-sorted-array) | - | Distinguish the first included position from the first excluded one.
Valid Palindrome | [NCIsPalindrome](http://localhost:8000/#/p/NCIsPalindrome) | [Opposing pointers](https://usaco.guide/silver/two-pointers) | - | Move inward while skipping irrelevant characters.
Two Sum II Input Array Is Sorted | [NCTwoIntegerSumIi](http://localhost:8000/#/p/NCTwoIntegerSumIi) | [Opposing pointers](https://usaco.guide/silver/two-pointers) | NCIsPalindrome | Decide which end of a sorted pair can safely move.
3Sum | [NCThreeIntegerSum](http://localhost:8000/#/p/NCThreeIntegerSum) | [Fixed anchor](https://usaco.guide/silver/two-pointers) | NCTwoIntegerSumIi | Fix one number and suppress duplicate answers.
Container With Most Water | [NCMaxWaterContainer](http://localhost:8000/#/p/NCMaxWaterContainer) | [Greedy pointers](https://usaco.guide/silver/two-pointers) | NCTwoIntegerSumIi | Explain why discarding the shorter side is safe.
Best Time to Buy and Sell Stock | [NCBuyAndSellCrypto](http://localhost:8000/#/p/NCBuyAndSellCrypto) | [Running minimum](https://usaco.guide/gold/sliding-window) | - | Keep the best earlier buying price during one pass.
Longest Substring Without Repeating Characters | [NCLongestSubstringWithoutDuplicates](http://localhost:8000/#/p/NCLongestSubstringWithoutDuplicates) | [Variable window](https://usaco.guide/gold/sliding-window) | - | Repair a window as soon as it contains a repeated character.
Permutation in String | [NCPermutationString](http://localhost:8000/#/p/NCPermutationString) | [Fixed window](https://usaco.guide/gold/sliding-window) | NCIsAnagram | Track the counts of a fixed-length window.
Minimum Window Substring | [NCMinimumWindowWithCharacters](http://localhost:8000/#/p/NCMinimumWindowWithCharacters) | [Minimum window](https://usaco.guide/gold/sliding-window) | NCLongestSubstringWithoutDuplicates | Shrink a valid window until one required count breaks.
Koko Eating Bananas | [NCEatingBananas](http://localhost:8000/#/p/NCEatingBananas) | [Answer search](https://usaco.guide/silver/binary-search) | NCBinarySearch | Convert a candidate speed into a yes-or-no test.
Search in Rotated Sorted Array | [NCFindTargetInRotatedSortedArray](http://localhost:8000/#/p/NCFindTargetInRotatedSortedArray) | [Rotated search](https://usaco.guide/silver/binary-search-sorted-array) | NCBinarySearch | Determine which half remains ordered after rotation.

### 3. Linked Lists, Stacks & Queues (9)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Reverse Linked List | [NCReverseALinkedList](http://localhost:8000/#/p/NCReverseALinkedList) | [Rewiring](https://usaco.guide/bronze/simulation) | - | Preserve the next pointer before reversing a link.
Merge Two Sorted Lists | [NCMergeTwoSortedLinkedLists](http://localhost:8000/#/p/NCMergeTwoSortedLinkedLists) | [Merging chains](https://usaco.guide/bronze/simulation) | NCReverseALinkedList | Attach the smaller head without losing either remaining chain.
Linked List Cycle | [NCLinkedListCycleDetection](http://localhost:8000/#/p/NCLinkedListCycleDetection) | [Fast and slow pointers](https://usaco.guide/silver/func-graphs) | NCReverseALinkedList | Explain how two speeds reveal a cycle.
Remove Nth Node From End of List | [NCRemoveNodeFromEndOfLinkedList](http://localhost:8000/#/p/NCRemoveNodeFromEndOfLinkedList) | [Pointer gaps](https://usaco.guide/bronze/simulation) | NCReverseALinkedList | Use the gap between pointers to count from the end.
LRU Cache | [NCLruCache](http://localhost:8000/#/p/NCLruCache) | [Recency tracking](https://usaco.guide/bronze/simulation) | NCReverseALinkedList | Combine fast lookup with recency updates and eviction.
Valid Parentheses | [NCValidateParentheses](http://localhost:8000/#/p/NCValidateParentheses) | [Matching pairs](https://usaco.guide/gold/stacks) | - | Match closing symbols with the latest unmatched opening.
Min Stack | [NCMinimumStack](http://localhost:8000/#/p/NCMinimumStack) | [Stack augmentation](https://usaco.guide/gold/stacks) | NCValidateParentheses | Store enough history to restore a minimum after a pop.
Daily Temperatures | [NCDailyTemperatures](http://localhost:8000/#/p/NCDailyTemperatures) | [Monotonic stack](https://usaco.guide/gold/stacks) | NCValidateParentheses | Resolve pending indices when a warmer day arrives.
Window Peaks | [WindowPeaks](http://localhost:8000/#/p/WindowPeaks) | [Monotonic deque](https://usaco.guide/gold/sliding-window) | NCDailyTemperatures,ReadingMarathon | Remove expired indices at one end and dominated candidates at the other.

### 4. Trees, BSTs & Tries (9)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Maximum Depth of Binary Tree | [NCDepthOfBinaryTree](http://localhost:8000/#/p/NCDepthOfBinaryTree) | [Tree height](https://usaco.guide/silver/intro-tree) | - | Define the depth returned by one call, including the empty case.
Org Chart | [OrgChart](http://localhost:8000/#/p/OrgChart) | [Subtree aggregation](https://usaco.guide/silver/intro-tree) | - | Define what each child returns before combining subtree sizes.
Invert Binary Tree | [NCInvertABinaryTree](http://localhost:8000/#/p/NCInvertABinaryTree) | [Recursive transformation](https://usaco.guide/silver/intro-tree) | NCDepthOfBinaryTree | Practice changing a tree through two recursive calls.
Diameter of Binary Tree | [NCBinaryTreeDiameter](http://localhost:8000/#/p/NCBinaryTreeDiameter) | [Postorder aggregation](https://usaco.guide/silver/intro-tree) | NCDepthOfBinaryTree | Distinguish the best complete path from the height a parent needs.
Same Tree | [NCSameBinaryTree](http://localhost:8000/#/p/NCSameBinaryTree) | [Parallel traversal](https://usaco.guide/silver/intro-tree) | NCDepthOfBinaryTree | Stop correctly when one or both nodes are absent.
Binary Tree Level Order Traversal | [NCLevelOrderTraversalOfBinaryTree](http://localhost:8000/#/p/NCLevelOrderTraversalOfBinaryTree) | [Level order](https://usaco.guide/silver/intro-tree) | NCDepthOfBinaryTree | Separate one breadth-first level from the next.
Validate Binary Search Tree | [NCValidBinarySearchTree](http://localhost:8000/#/p/NCValidBinarySearchTree) | [BST bounds](https://usaco.guide/silver/intro-tree) | NCDepthOfBinaryTree | Carry ancestor bounds through a recursive call.
Kth Smallest Element in a BST | [NCKthSmallestIntegerInBst](http://localhost:8000/#/p/NCKthSmallestIntegerInBst) | [Inorder traversal](https://usaco.guide/silver/intro-tree) | NCValidBinarySearchTree | Use the sorted order of an inorder traversal.
Implement Trie Prefix Tree | [NCImplementPrefixTree](http://localhost:8000/#/p/NCImplementPrefixTree) | [Prefix tree](https://usaco.guide/silver/intro-tree) | - | Store shared prefixes while marking complete words separately.

### 5. Backtracking (5)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Subsets | [NCSubsets](http://localhost:8000/#/p/NCSubsets) | [Include or skip](https://usaco.guide/bronze/complete-rec) | - | Trace the choice to include or skip one element.
Permutations | [NCPermutations](http://localhost:8000/#/p/NCPermutations) | [Permutation backtracking](https://usaco.guide/bronze/complete-rec) | NCSubsets | Restore a choice before trying the next unused element.
Blocked Queens | [BlockedQueens](http://localhost:8000/#/p/BlockedQueens) | [Constraint search](https://usaco.guide/bronze/complete-rec) | NCPermutations | Prune a partial placement as soon as a column or diagonal conflicts.
Combination Sum | [NCCombinationTargetSum](http://localhost:8000/#/p/NCCombinationTargetSum) | [Choice reuse](https://usaco.guide/bronze/complete-rec) | NCSubsets | Control reuse by choosing the next starting index.
Word Search | [NCSearchForWord](http://localhost:8000/#/p/NCSearchForWord) | [Grid backtracking](https://usaco.guide/bronze/complete-rec) | NCSubsets | Mark a cell for one path and restore it on return.

### 6. Graphs & Graph Traversal (10)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Counting Rooms | [CountingRooms](http://localhost:8000/#/p/CountingRooms) | [Flood fill](https://usaco.guide/silver/flood-fill) | - | Mark an entire connected region before counting another.
Packet Route | [PacketRoute](http://localhost:8000/#/p/PacketRoute) | [Unweighted BFS](https://usaco.guide/gold/unweighted-shortest-paths) | - | Record the predecessor on first discovery to reconstruct a shortest path.
Two Teams | [TwoTeams](http://localhost:8000/#/p/TwoTeams) | [Graph coloring](https://usaco.guide/silver/graph-traversal) | PacketRoute | Propagate opposite colors and identify a contradiction.
Friend Groups | [UnionQueries](http://localhost:8000/#/p/UnionQueries) | [Union-find](https://usaco.guide/gold/dsu) | - | Track which nodes share a representative as edges arrive.
Course Planner | [CoursePlanner](http://localhost:8000/#/p/CoursePlanner) | [Topological sort](https://usaco.guide/gold/toposort) | PacketRoute | Release a course only when its last prerequisite clears.
Shortest Routes | [ShortestRoutes](http://localhost:8000/#/p/ShortestRoutes) | [Dijkstra](https://usaco.guide/gold/shortest-paths) | PacketRoute | Choose the cheapest pending distance when hop count no longer suffices.
Clone Graph | [NCCloneGraph](http://localhost:8000/#/p/NCCloneGraph) | [Graph copying](https://usaco.guide/silver/graph-traversal) | - | Remember the copy of each vertex before following cycles.
Number of Connected Components in an Undirected Graph | [NCCountConnectedComponents](http://localhost:8000/#/p/NCCountConnectedComponents) | [Connected components](https://usaco.guide/gold/dsu) | - | Restart a traversal for each unseen component.
Rotting Oranges | [NCRottingFruit](http://localhost:8000/#/p/NCRottingFruit) | [Multi-source BFS](https://usaco.guide/silver/graph-traversal) | CountingRooms | Advance all sources together and detect unreachable cells.
Course Schedule | [NCCourseSchedule](http://localhost:8000/#/p/NCCourseSchedule) | [Cycle detection](https://usaco.guide/gold/toposort) | NCCountConnectedComponents | Identify when dependencies prevent progress.

### 7. Heaps, Intervals & Greedy Algorithms (8)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Film Festival | [FilmFestival](http://localhost:8000/#/p/FilmFestival) | [Interval scheduling](https://usaco.guide/silver/greedy-sorting) | - | Explain why the earliest finish preserves future options.
Peak Occupancy | [PeakOccupancy](http://localhost:8000/#/p/PeakOccupancy) | [Sweep line](https://usaco.guide/silver/sorting-custom) | - | Order simultaneous departures and arrivals to allow room reuse.
Hotel Desk | [HotelDesk](http://localhost:8000/#/p/HotelDesk) | [Heap allocation](https://usaco.guide/silver/priority-queues) | PeakOccupancy | Track the earliest available room while retaining assignment IDs.
Freelancer Deadlines | [Deadlines](http://localhost:8000/#/p/Deadlines) | [Greedy heap](https://usaco.guide/silver/priority-queues) | - | Remove the longest selected job when a deadline becomes impossible.
Kth Largest Element in a Stream | [NCKthLargestIntegerInAStream](http://localhost:8000/#/p/NCKthLargestIntegerInAStream) | [Bounded heap](https://usaco.guide/silver/priority-queues) | - | Keep just enough large values to answer the next query.
K Closest Points to Origin | [NCKClosestPointsToOrigin](http://localhost:8000/#/p/NCKClosestPointsToOrigin) | [Top k](https://usaco.guide/silver/priority-queues) | NCKthLargestIntegerInAStream | Rank records by a derived distance instead of raw value.
Jump Game | [NCJumpGame](http://localhost:8000/#/p/NCJumpGame) | [Reachability](https://usaco.guide/bronze/intro-greedy) | - | Prove that the farthest reachable index summarizes earlier jumps.
Merge Intervals | [NCMergeIntervals](http://localhost:8000/#/p/NCMergeIntervals) | [Interval merging](https://usaco.guide/silver/greedy-sorting) | - | Sort intervals and maintain the endpoint of the active merge.

### 8. Dynamic Programming (13)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Climbing Stairs | [NCClimbingStairs](http://localhost:8000/#/p/NCClimbingStairs) | [Counting DP](https://usaco.guide/gold/intro-dp) | - | Derive a recurrence by considering the final step.
House Robber | [NCHouseRobber](http://localhost:8000/#/p/NCHouseRobber) | [Take or skip](https://usaco.guide/gold/intro-dp) | NCClimbingStairs | Compare taking and skipping one value before writing code.
Rising Prices | [RisingPrices](http://localhost:8000/#/p/RisingPrices) | [Subsequence tails](https://usaco.guide/gold/lis) | LampPosts | Keep the smallest possible end for each achievable length.
Change Combinations | [ChangeCombinations](http://localhost:8000/#/p/ChangeCombinations) | [Combination DP](https://usaco.guide/gold/knapsack) | NCClimbingStairs | Choose loop order so each multiset contributes once.
Decode Ways | [NCDecodeWays](http://localhost:8000/#/p/NCDecodeWays) | [Prefix decoding](https://usaco.guide/gold/intro-dp) | NCClimbingStairs | Decide whether one or two characters can finish a valid decoding.
Coin Change | [NCCoinChange](http://localhost:8000/#/p/NCCoinChange) | [Minimum-cost DP](https://usaco.guide/gold/knapsack) | NCClimbingStairs | Minimize the number of choices and handle unreachable totals.
Bookshop Budget | [Bookshop](http://localhost:8000/#/p/Bookshop) | [0/1 knapsack](https://usaco.guide/gold/knapsack) | NCCoinChange | Traverse budgets backward to prevent using one item twice.
Office Party | [OfficeParty](http://localhost:8000/#/p/OfficeParty) | [Tree DP](https://usaco.guide/gold/dp-trees) | OrgChart,Bookshop | Return separate take and skip values to encode the parent constraint.
Word Break | [NCWordBreak](http://localhost:8000/#/p/NCWordBreak) | [Prefix segmentation](https://usaco.guide/gold/intro-dp) | NCClimbingStairs | Track which prefixes can be split into dictionary words.
Partition Equal Subset Sum | [NCPartitionEqualSubsetSum](http://localhost:8000/#/p/NCPartitionEqualSubsetSum) | [Subset reachability](https://usaco.guide/gold/knapsack) | NCHouseRobber | Update reachable sums without using the same number twice.
Unique Paths | [NCCountPaths](http://localhost:8000/#/p/NCCountPaths) | [Grid DP](https://usaco.guide/gold/paths-grids) | NCClimbingStairs | Build a grid state from its two incoming directions.
Common Thread | [CommonThread](http://localhost:8000/#/p/CommonThread) | [Prefix-pair DP](https://usaco.guide/gold/paths-grids) | NCCountPaths | Decide whether to match characters or drop one prefix endpoint.
Edit Distance | [NCEditDistance](http://localhost:8000/#/p/NCEditDistance) | [Edit distance](https://usaco.guide/gold/intro-dp) | CommonThread | Translate insertion, deletion and replacement into neighboring cells.

## Reinforcement

### 1. Arrays & Hashing (24)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Two Gifts | [TwoGifts](http://localhost:8000/#/p/TwoGifts) | [Complement lookup](https://usaco.guide/silver/two-pointers) | NCTwoIntegerSum | Practice the complement lookup variation with a different input or output rule.
Orchard Rectangles | [RectangleSums](http://localhost:8000/#/p/RectangleSums) | [Introduction to Prefix Sums](https://usaco.guide/silver/prefix-sums) | RangeSums | Extend prefix inclusion-exclusion to two dimensions.
Fair Stretches | [FairStretches](http://localhost:8000/#/p/FairStretches) | [Introduction to Prefix Sums](https://usaco.guide/silver/prefix-sums) | CountSubarrays | Transform digits into a zero-sum count.
Divisible Streaks | [DivisibleStreaks](http://localhost:8000/#/p/DivisibleStreaks) | [More on Prefix Sums](https://usaco.guide/silver/more-prefix-sums) | CountSubarrays | Group prefixes by remainder instead of exact value.
Even Digits | [EvenDigits](http://localhost:8000/#/p/EvenDigits) | [Intro to Bitwise Operators](https://usaco.guide/silver/intro-bitwise) | CountSubarrays | Encode parity with a small bit mask.
Letter Blocks | [BlockGame](http://localhost:8000/#/p/BlockGame) | [Simulation](https://usaco.guide/bronze/simulation) | AssociativeArray | Compare per-letter counts across alternatives.
Where Am I? | [WhereAmI](http://localhost:8000/#/p/WhereAmI) | [Introduction to Sets & Maps](https://usaco.guide/bronze/intro-sets) | DistinctNumbers | Test uniqueness of substrings with a set.
Don't Be Last | [DontBeLast](http://localhost:8000/#/p/DontBeLast) | [Introduction to Sets & Maps](https://usaco.guide/bronze/intro-sets) | AssociativeArray | Practice grouping totals and handling ties.
Genome Clues | [GenomeClues](http://localhost:8000/#/p/GenomeClues) | [Basic Complete Search](https://usaco.guide/bronze/intro-complete) | DistinctNumbers | Compare sets at each position.
Contains Duplicate | [NCDuplicateInteger](http://localhost:8000/#/p/NCDuplicateInteger) | [Arrays & Hashing](https://usaco.guide/bronze/intro-sets) | - | Additional practice in arrays & hashing with Contains Duplicate.
Top K Frequent Elements | [NCTopKElementsInList](http://localhost:8000/#/p/NCTopKElementsInList) | [Arrays & Hashing](https://usaco.guide/bronze/intro-sets) | - | Additional practice in arrays & hashing with Top K Frequent Elements.
Encode and Decode Strings | [NCStringEncodeAndDecode](http://localhost:8000/#/p/NCStringEncodeAndDecode) | [Arrays & Hashing](https://usaco.guide/bronze/intro-sets) | - | Additional practice in arrays & hashing with Encode and Decode Strings.
Valid Sudoku | [NCValidSudoku](http://localhost:8000/#/p/NCValidSudoku) | [Arrays & Hashing](https://usaco.guide/bronze/intro-sets) | - | Additional practice in arrays & hashing with Valid Sudoku.
Number of 1 Bits | [NCNumberOfOneBits](http://localhost:8000/#/p/NCNumberOfOneBits) | [Bit Manipulation](https://usaco.guide/silver/intro-bitwise) | - | Additional practice in bit manipulation with Number of 1 Bits.
Counting Bits | [NCCountingBits](http://localhost:8000/#/p/NCCountingBits) | [Bit Manipulation](https://usaco.guide/silver/intro-bitwise) | - | Additional practice in bit manipulation with Counting Bits.
Reverse Bits | [NCReverseBits](http://localhost:8000/#/p/NCReverseBits) | [Bit Manipulation](https://usaco.guide/silver/intro-bitwise) | - | Additional practice in bit manipulation with Reverse Bits.
Missing Number | [NCMissingNumber](http://localhost:8000/#/p/NCMissingNumber) | [Bit Manipulation](https://usaco.guide/silver/intro-bitwise) | - | Additional practice in bit manipulation with Missing Number.
Reverse Integer | [NCReverseInteger](http://localhost:8000/#/p/NCReverseInteger) | [Bit Manipulation](https://usaco.guide/silver/intro-bitwise) | - | Additional practice in bit manipulation with Reverse Integer.
Rotate Image | [NCRotateMatrix](http://localhost:8000/#/p/NCRotateMatrix) | [Math & Geometry](https://usaco.guide/bronze/simulation) | - | Additional practice in math & geometry with Rotate Image.
Set Matrix Zeroes | [NCSetZeroesInMatrix](http://localhost:8000/#/p/NCSetZeroesInMatrix) | [Math & Geometry](https://usaco.guide/bronze/simulation) | - | Additional practice in math & geometry with Set Matrix Zeroes.
Happy Number | [NCNonCyclicalNumber](http://localhost:8000/#/p/NCNonCyclicalNumber) | [Math & Geometry](https://usaco.guide/bronze/simulation) | - | Additional practice in math & geometry with Happy Number.
Plus One | [NCPlusOne](http://localhost:8000/#/p/NCPlusOne) | [Math & Geometry](https://usaco.guide/bronze/simulation) | - | Additional practice in math & geometry with Plus One.
Pow(x, n) | [NCPowXN](http://localhost:8000/#/p/NCPowXN) | [Math & Geometry](https://usaco.guide/gold/modular) | - | Additional practice in math & geometry with Pow(x, n).
Multiply Strings | [NCMultiplyStrings](http://localhost:8000/#/p/NCMultiplyStrings) | [Math & Geometry](https://usaco.guide/bronze/simulation) | - | Additional practice in math & geometry with Multiply Strings.

### 2. Two Pointers, Sliding Window & Binary Search (12)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Three Gifts | [ThreeGifts](http://localhost:8000/#/p/ThreeGifts) | [Fixed anchor](https://usaco.guide/silver/two-pointers) | NCThreeIntegerSum | Practice the fixed anchor variation with a different input or output rule.
Anagram Windows | [AnagramWindows](http://localhost:8000/#/p/AnagramWindows) | [Fixed window](https://usaco.guide/gold/hashing) | NCPermutationString | Practice the fixed window variation with a different input or output rule.
Bakery Ovens | [BakeryOvens](http://localhost:8000/#/p/BakeryOvens) | [Answer search](https://usaco.guide/silver/binary-search) | NCEatingBananas | Practice the answer search variation with a different input or output rule.
Two Showcases | [TwoShowcases](http://localhost:8000/#/p/TwoShowcases) | [Two Pointers](https://usaco.guide/silver/two-pointers) | ReadingMarathon | Combine two disjoint valid windows.
Median Boost | [MedianBoost](http://localhost:8000/#/p/MedianBoost) | [Binary Search](https://usaco.guide/silver/binary-search) | NCEatingBananas | Change the feasibility check to a median budget.
Reading Plan | [ReadingPlan](http://localhost:8000/#/p/ReadingPlan) | [Binary Search](https://usaco.guide/silver/binary-search) | NCEatingBananas | Pack consecutive items greedily inside a feasibility test.
Equal Heights | [EqualHeights](http://localhost:8000/#/p/EqualHeights) | [Optimizing Unimodal Functions](https://usaco.guide/gold/ternary-search) | LampPosts | Compare adjacent costs to search a convex objective.
Trapping Rain Water | [NCTrappingRainWater](http://localhost:8000/#/p/NCTrappingRainWater) | [Two Pointers](https://usaco.guide/silver/two-pointers) | - | Additional practice in two pointers with Trapping Rain Water.
Longest Repeating Character Replacement | [NCLongestRepeatingSubstringWithReplacement](http://localhost:8000/#/p/NCLongestRepeatingSubstringWithReplacement) | [Sliding Window](https://usaco.guide/gold/sliding-window) | - | Additional practice in sliding window with Longest Repeating Character Replacement.
Search a 2D Matrix | [NCSearch2dMatrix](http://localhost:8000/#/p/NCSearch2dMatrix) | [Binary Search](https://usaco.guide/silver/binary-search-sorted-array) | - | Additional practice in binary search with Search a 2D Matrix.
Find Minimum in Rotated Sorted Array | [NCFindMinimumInRotatedSortedArray](http://localhost:8000/#/p/NCFindMinimumInRotatedSortedArray) | [Binary Search](https://usaco.guide/silver/binary-search-sorted-array) | - | Additional practice in binary search with Find Minimum in Rotated Sorted Array.
Time Based Key Value Store | [NCTimeBasedKeyValueStore](http://localhost:8000/#/p/NCTimeBasedKeyValueStore) | [Binary Search](https://usaco.guide/silver/binary-search-sorted-array) | - | Additional practice in binary search with Time Based Key Value Store.

### 3. Linked Lists, Stacks & Queues (12)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Previous Cheaper | [PreviousCheaper](http://localhost:8000/#/p/PreviousCheaper) | [Monotonic stack](https://usaco.guide/gold/stacks) | NCDailyTemperatures | Practice the monotonic stack variation with a different input or output rule.
Stable Readings | [StableReadings](http://localhost:8000/#/p/StableReadings) | [Sliding Window](https://usaco.guide/gold/sliding-window) | WindowPeaks | Maintain minimum and maximum deques together.
Weakest Link Total | [SumOfMinimums](http://localhost:8000/#/p/SumOfMinimums) | [Stacks](https://usaco.guide/gold/stacks) | NCDailyTemperatures | Assign each subarray minimum a single owner when ties occur.
Team Strength | [TeamStrength](http://localhost:8000/#/p/TeamStrength) | [Stacks](https://usaco.guide/gold/stacks) | NCDailyTemperatures | Translate smaller neighbors into a span for each height.
Reorder List | [NCReorderLinkedList](http://localhost:8000/#/p/NCReorderLinkedList) | [Linked List](https://usaco.guide/bronze/simulation) | - | Additional practice in linked list with Reorder List.
Copy List With Random Pointer | [NCCopyLinkedListWithRandomPointer](http://localhost:8000/#/p/NCCopyLinkedListWithRandomPointer) | [Linked List](https://usaco.guide/bronze/intro-sets) | - | Additional practice in linked list with Copy List With Random Pointer.
Add Two Numbers | [NCAddTwoNumbers](http://localhost:8000/#/p/NCAddTwoNumbers) | [Linked List](https://usaco.guide/bronze/simulation) | - | Additional practice in linked list with Add Two Numbers.
Find the Duplicate Number | [NCFindDuplicateInteger](http://localhost:8000/#/p/NCFindDuplicateInteger) | [Linked List](https://usaco.guide/silver/func-graphs) | - | Additional practice in linked list with Find the Duplicate Number.
Merge K Sorted Lists | [NCMergeKSortedLinkedLists](http://localhost:8000/#/p/NCMergeKSortedLinkedLists) | [Linked List](https://usaco.guide/silver/priority-queues) | - | Additional practice in linked list with Merge K Sorted Lists.
Evaluate Reverse Polish Notation | [NCEvaluateReversePolishNotation](http://localhost:8000/#/p/NCEvaluateReversePolishNotation) | [Stack](https://usaco.guide/gold/stacks) | - | Additional practice in stack with Evaluate Reverse Polish Notation.
Car Fleet | [NCCarFleet](http://localhost:8000/#/p/NCCarFleet) | [Stack](https://usaco.guide/gold/stacks) | - | Additional practice in stack with Car Fleet.
Largest Rectangle in Histogram | [NCLargestRectangleInHistogram](http://localhost:8000/#/p/NCLargestRectangleInHistogram) | [Stack](https://usaco.guide/gold/stacks) | - | Additional practice in stack with Largest Rectangle in Histogram.

### 4. Trees, BSTs & Tries (13)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Network Span | [NetworkSpan](http://localhost:8000/#/p/NetworkSpan) | [Tree diameter](https://usaco.guide/silver/intro-tree) | NCBinaryTreeDiameter | Practice the tree diameter variation with a different input or output rule.
Flower Beds | [FlowerBeds](http://localhost:8000/#/p/FlowerBeds) | [Introduction to Tree Algorithms](https://usaco.guide/silver/intro-tree) | OrgChart | Relate the needed colors to local branching.
Farthest Office | [FarthestFromEach](http://localhost:8000/#/p/FarthestFromEach) | [DP on Trees - Solving For All Roots](https://usaco.guide/gold/all-roots) | NCBinaryTreeDiameter | Reuse diameter endpoints for every node.
Courier Distances | [CourierDistances](http://localhost:8000/#/p/CourierDistances) | [LCA with Euler Tour](https://usaco.guide/gold/lca-euler) | OrgChart | Precompute ancestors for repeated distance queries.
Fast Power | [FastPower](http://localhost:8000/#/p/FastPower) | [Modular Arithmetic](https://usaco.guide/gold/modular) | - | Practice halving an exponent and combining the result.
Balanced Binary Tree | [NCBalancedBinaryTree](http://localhost:8000/#/p/NCBalancedBinaryTree) | [Trees](https://usaco.guide/silver/intro-tree) | - | Additional practice in trees with Balanced Binary Tree.
Subtree of Another Tree | [NCSubtreeOfABinaryTree](http://localhost:8000/#/p/NCSubtreeOfABinaryTree) | [Trees](https://usaco.guide/silver/intro-tree) | - | Additional practice in trees with Subtree of Another Tree.
Lowest Common Ancestor of a Binary Search Tree | [NCLowestCommonAncestorInBinarySearchTree](http://localhost:8000/#/p/NCLowestCommonAncestorInBinarySearchTree) | [Trees](https://usaco.guide/silver/intro-tree) | - | Additional practice in trees with Lowest Common Ancestor of a Binary Search Tree.
Binary Tree Right Side View | [NCBinaryTreeRightSideView](http://localhost:8000/#/p/NCBinaryTreeRightSideView) | [Trees](https://usaco.guide/silver/intro-tree) | - | Additional practice in trees with Binary Tree Right Side View.
Count Good Nodes in Binary Tree | [NCCountGoodNodesInBinaryTree](http://localhost:8000/#/p/NCCountGoodNodesInBinaryTree) | [Trees](https://usaco.guide/silver/intro-tree) | - | Additional practice in trees with Count Good Nodes in Binary Tree.
Construct Binary Tree from Preorder and Inorder Traversal | [NCBinaryTreeFromPreorderAndInorderTraversal](http://localhost:8000/#/p/NCBinaryTreeFromPreorderAndInorderTraversal) | [Trees](https://usaco.guide/silver/intro-tree) | - | Additional practice in trees with Construct Binary Tree from Preorder and Inorder Traversal.
Binary Tree Maximum Path Sum | [NCBinaryTreeMaximumPathSum](http://localhost:8000/#/p/NCBinaryTreeMaximumPathSum) | [Trees](https://usaco.guide/gold/dp-trees) | - | Additional practice in trees with Binary Tree Maximum Path Sum.
Design Add and Search Words Data Structure | [NCDesignWordSearchDataStructure](http://localhost:8000/#/p/NCDesignWordSearchDataStructure) | [Tries](https://usaco.guide/silver/intro-tree) | - | Additional practice in tries with Design Add and Search Words Data Structure.

### 5. Backtracking (11)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
All Arrangements | [AllArrangements](http://localhost:8000/#/p/AllArrangements) | [Permutation backtracking](https://usaco.guide/bronze/complete-rec) | NCPermutations | Practice the permutation backtracking variation with a different input or output rule.
Shell Game | [ShellGame](http://localhost:8000/#/p/ShellGame) | [Simulation](https://usaco.guide/bronze/simulation) | - | Warm up by enumerating possible initial states.
Farthest Pair | [MaxDistance](http://localhost:8000/#/p/MaxDistance) | [Basic Complete Search](https://usaco.guide/bronze/intro-complete) | - | Practice enumerating pairs exactly once.
Lineup Rules | [LivestockLineup](http://localhost:8000/#/p/LivestockLineup) | [Complete Search with Recursion](https://usaco.guide/bronze/complete-rec) | NCPermutations | Filter arrangements with adjacency requirements.
Cooling Plan | [CoolingPlan](http://localhost:8000/#/p/CoolingPlan) | [Complete Search with Recursion](https://usaco.guide/bronze/complete-rec) | NCPermutations | Switch from ordering choices to selecting a subset.
Combination Sum II | [NCCombinationTargetSumIi](http://localhost:8000/#/p/NCCombinationTargetSumIi) | [Backtracking](https://usaco.guide/bronze/complete-rec) | - | Additional practice in backtracking with Combination Sum II.
Subsets II | [NCSubsetsIi](http://localhost:8000/#/p/NCSubsetsIi) | [Backtracking](https://usaco.guide/bronze/complete-rec) | - | Additional practice in backtracking with Subsets II.
Generate Parentheses | [NCGenerateParentheses](http://localhost:8000/#/p/NCGenerateParentheses) | [Backtracking](https://usaco.guide/bronze/complete-rec) | - | Additional practice in backtracking with Generate Parentheses.
Palindrome Partitioning | [NCPalindromePartitioning](http://localhost:8000/#/p/NCPalindromePartitioning) | [Backtracking](https://usaco.guide/bronze/complete-rec) | - | Additional practice in backtracking with Palindrome Partitioning.
Letter Combinations of a Phone Number | [NCCombinationsOfAPhoneNumber](http://localhost:8000/#/p/NCCombinationsOfAPhoneNumber) | [Backtracking](https://usaco.guide/bronze/complete-rec) | - | Additional practice in backtracking with Letter Combinations of a Phone Number.
N Queens | [NCNQueens](http://localhost:8000/#/p/NCNQueens) | [Backtracking](https://usaco.guide/bronze/complete-rec) | - | Additional practice in backtracking with N Queens.

### 6. Graphs & Graph Traversal (26)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Ski Trail | [SkiTrail](http://localhost:8000/#/p/SkiTrail) | [Flood Fill](https://usaco.guide/silver/flood-fill) | NCEatingBananas,CountingRooms | Replace arithmetic feasibility with grid reachability.
Nearest Charger | [NearestCharger](http://localhost:8000/#/p/NearestCharger) | [Multi-source BFS](https://usaco.guide/gold/unweighted-shortest-paths) | NCRottingFruit | Practice the multi-source bfs variation with a different input or output rule.
Ice Survey | [IceRegions](http://localhost:8000/#/p/IceRegions) | [Flood Fill](https://usaco.guide/silver/flood-fill) | CountingRooms | Accumulate area and perimeter during traversal.
Rewiring the Lab | [Rewiring](http://localhost:8000/#/p/Rewiring) | [Graph Traversal](https://usaco.guide/silver/graph-traversal) | UnionQueries | Translate the component count into a rewiring cost.
Radio Relay | [RadioRelay](http://localhost:8000/#/p/RadioRelay) | [Graph Traversal](https://usaco.guide/silver/graph-traversal) | CountingRooms | Distinguish one-way reachability from undirected components.
Route Audit | [RouteAudit](http://localhost:8000/#/p/RouteAudit) | [Graph Traversal](https://usaco.guide/silver/graph-traversal) | PacketRoute | Repeat reachability on reversed edges.
Merge Customer Profiles | [MergeAccounts](http://localhost:8000/#/p/MergeAccounts) | [Disjoint Set Union](https://usaco.guide/gold/dsu) | UnionQueries,AssociativeArray | Join records by a shared key.
Growing Kingdom | [GrowingKingdom](http://localhost:8000/#/p/GrowingKingdom) | [Disjoint Set Union](https://usaco.guide/gold/dsu) | UnionQueries | Update component statistics after each union.
Cable Network | [CableNetwork](http://localhost:8000/#/p/CableNetwork) | [Minimum Spanning Trees](https://usaco.guide/gold/mst) | UnionQueries | Sort edges and reject cycles when building a spanning tree.
Round Trip | [RoundTrip](http://localhost:8000/#/p/RoundTrip) | [Topological Sort](https://usaco.guide/gold/toposort) | CoursePlanner | Use active DFS states to recover an actual cycle.
Maze Runner | [MazeRunner](http://localhost:8000/#/p/MazeRunner) | [Shortest Paths with Unweighted Edges](https://usaco.guide/gold/unweighted-shortest-paths) | PacketRoute,CountingRooms | Reconstruct directions on a grid.
All-Pairs Routes | [AllPairsRoutes](http://localhost:8000/#/p/AllPairsRoutes) | [Shortest Paths with Non-Negative Edge Weights](https://usaco.guide/gold/shortest-paths) | ShortestRoutes | Compare single-source paths with all-pairs relaxation.
Counting Fastest Routes | [FastestRoutes](http://localhost:8000/#/p/FastestRoutes) | [Shortest Paths with Non-Negative Edge Weights](https://usaco.guide/gold/shortest-paths) | ShortestRoutes | Count ties during shortest-path relaxation.
Demolition Path | [BreakWalls](http://localhost:8000/#/p/BreakWalls) | [Shortest Paths with Unweighted Edges](https://usaco.guide/gold/unweighted-shortest-paths) | ShortestRoutes | Specialize the frontier to two possible edge costs.
Travel Voucher | [TravelVoucher](http://localhost:8000/#/p/TravelVoucher) | [Shortest Paths with Non-Negative Edge Weights](https://usaco.guide/gold/shortest-paths) | ShortestRoutes | Carry one additional state for discount use.
Max Area of Island | [NCMaxAreaOfIsland](http://localhost:8000/#/p/NCMaxAreaOfIsland) | [Graphs](https://usaco.guide/silver/graph-traversal) | - | Additional practice in graphs with Max Area of Island.
Walls and Gates | [NCIslandsAndTreasure](http://localhost:8000/#/p/NCIslandsAndTreasure) | [Graphs](https://usaco.guide/silver/graph-traversal) | - | Additional practice in graphs with Walls and Gates.
Pacific Atlantic Water Flow | [NCPacificAtlanticWaterFlow](http://localhost:8000/#/p/NCPacificAtlanticWaterFlow) | [Graphs](https://usaco.guide/silver/graph-traversal) | - | Additional practice in graphs with Pacific Atlantic Water Flow.
Surrounded Regions | [NCSurroundedRegions](http://localhost:8000/#/p/NCSurroundedRegions) | [Graphs](https://usaco.guide/silver/graph-traversal) | - | Additional practice in graphs with Surrounded Regions.
Graph Valid Tree | [NCValidTree](http://localhost:8000/#/p/NCValidTree) | [Graphs](https://usaco.guide/silver/graph-traversal) | - | Additional practice in graphs with Graph Valid Tree.
Redundant Connection | [NCRedundantConnection](http://localhost:8000/#/p/NCRedundantConnection) | [Graphs](https://usaco.guide/gold/dsu) | - | Additional practice in graphs with Redundant Connection.
Word Ladder | [NCWordLadder](http://localhost:8000/#/p/NCWordLadder) | [Graphs](https://usaco.guide/gold/unweighted-shortest-paths) | - | Additional practice in graphs with Word Ladder.
Network Delay Time | [NCNetworkDelayTime](http://localhost:8000/#/p/NCNetworkDelayTime) | [Advanced Graphs](https://usaco.guide/gold/shortest-paths) | - | Additional practice in advanced graphs with Network Delay Time.
Min Cost to Connect All Points | [NCMinCostToConnectPoints](http://localhost:8000/#/p/NCMinCostToConnectPoints) | [Advanced Graphs](https://usaco.guide/gold/mst) | - | Additional practice in advanced graphs with Min Cost to Connect All Points.
Swim in Rising Water | [NCSwimInRisingWater](http://localhost:8000/#/p/NCSwimInRisingWater) | [Advanced Graphs](https://usaco.guide/gold/shortest-paths) | - | Additional practice in advanced graphs with Swim in Rising Water.
Cheapest Flights Within K Stops | [NCCheapestFlightPath](http://localhost:8000/#/p/NCCheapestFlightPath) | [Advanced Graphs](https://usaco.guide/gold/shortest-paths) | - | Additional practice in advanced graphs with Cheapest Flights Within K Stops.

### 7. Heaps, Intervals & Greedy Algorithms (21)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Study Plan | [StudyPlan](http://localhost:8000/#/p/StudyPlan) | [Greedy Algorithms with Sorting](https://usaco.guide/silver/greedy-sorting) | - | Warm up by sorting choices by cost.
Assignment Rush | [AssignmentRush](http://localhost:8000/#/p/AssignmentRush) | [Greedy Algorithms with Sorting](https://usaco.guide/silver/greedy-sorting) | FilmFestival | Justify the order by exchanging adjacent tasks.
Mountain Skyline | [MountainSkyline](http://localhost:8000/#/p/MountainSkyline) | [Custom Comparators and Coordinate Compression](https://usaco.guide/silver/sorting-custom) | FilmFestival | Break ties carefully when sorting nested intervals.
Tasting Line | [TastingLine](http://localhost:8000/#/p/TastingLine) | [Priority Queues](https://usaco.guide/silver/priority-queues) | HotelDesk | Separate the arrival stream from the waiting queue.
Screening Rooms | [ScreeningRooms](http://localhost:8000/#/p/ScreeningRooms) | [More Operations on Sorted Sets](https://usaco.guide/gold/intro-sorted-sets) | FilmFestival | Schedule on multiple resources.
Fence Painting | [FencePainting](http://localhost:8000/#/p/FencePainting) | [Rectangle Geometry](https://usaco.guide/bronze/rect-geo) | - | Practice subtracting the overlap of two intervals.
Gene Flips | [MadScientist](http://localhost:8000/#/p/MadScientist) | [Introduction to Greedy](https://usaco.guide/bronze/intro-greedy) | - | Recognize each mismatch run as one operation.
Last Stone Weight | [NCLastStoneWeight](http://localhost:8000/#/p/NCLastStoneWeight) | [Heap / Priority Queue](https://usaco.guide/silver/priority-queues) | - | Additional practice in heap / priority queue with Last Stone Weight.
Kth Largest Element in an Array | [NCKthLargestElementInAnArray](http://localhost:8000/#/p/NCKthLargestElementInAnArray) | [Heap / Priority Queue](https://usaco.guide/silver/priority-queues) | - | Additional practice in heap / priority queue with Kth Largest Element in an Array.
Task Scheduler | [NCTaskScheduling](http://localhost:8000/#/p/NCTaskScheduling) | [Heap / Priority Queue](https://usaco.guide/silver/priority-queues) | - | Additional practice in heap / priority queue with Task Scheduler.
Find Median From Data Stream | [NCFindMedianInADataStream](http://localhost:8000/#/p/NCFindMedianInADataStream) | [Heap / Priority Queue](https://usaco.guide/silver/priority-queues) | - | Additional practice in heap / priority queue with Find Median From Data Stream.
Jump Game II | [NCJumpGameIi](http://localhost:8000/#/p/NCJumpGameIi) | [Greedy](https://usaco.guide/bronze/intro-greedy) | - | Additional practice in greedy with Jump Game II.
Gas Station | [NCGasStation](http://localhost:8000/#/p/NCGasStation) | [Greedy](https://usaco.guide/bronze/intro-greedy) | - | Additional practice in greedy with Gas Station.
Hand of Straights | [NCHandOfStraights](http://localhost:8000/#/p/NCHandOfStraights) | [Greedy](https://usaco.guide/bronze/intro-greedy) | - | Additional practice in greedy with Hand of Straights.
Merge Triplets to Form Target Triplet | [NCMergeTripletsToFormTarget](http://localhost:8000/#/p/NCMergeTripletsToFormTarget) | [Greedy](https://usaco.guide/bronze/intro-greedy) | - | Additional practice in greedy with Merge Triplets to Form Target Triplet.
Partition Labels | [NCPartitionLabels](http://localhost:8000/#/p/NCPartitionLabels) | [Greedy](https://usaco.guide/bronze/intro-greedy) | - | Additional practice in greedy with Partition Labels.
Valid Parenthesis String | [NCValidParenthesisString](http://localhost:8000/#/p/NCValidParenthesisString) | [Greedy](https://usaco.guide/bronze/intro-greedy) | - | Additional practice in greedy with Valid Parenthesis String.
Insert Interval | [NCInsertNewInterval](http://localhost:8000/#/p/NCInsertNewInterval) | [Intervals](https://usaco.guide/silver/greedy-sorting) | - | Additional practice in intervals with Insert Interval.
Non Overlapping Intervals | [NCNonOverlappingIntervals](http://localhost:8000/#/p/NCNonOverlappingIntervals) | [Intervals](https://usaco.guide/silver/greedy-sorting) | - | Additional practice in intervals with Non Overlapping Intervals.
Meeting Rooms | [NCMeetingSchedule](http://localhost:8000/#/p/NCMeetingSchedule) | [Intervals](https://usaco.guide/silver/greedy-sorting) | - | Additional practice in intervals with Meeting Rooms.
Meeting Rooms II | [NCMeetingScheduleIi](http://localhost:8000/#/p/NCMeetingScheduleIi) | [Intervals](https://usaco.guide/silver/greedy-sorting) | - | Additional practice in intervals with Meeting Rooms II.

### 8. Dynamic Programming (24)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Dice Sums | [DiceSums](http://localhost:8000/#/p/DiceSums) | [Counting DP](https://usaco.guide/gold/knapsack) | NCClimbingStairs | Practice the counting dp variation with a different input or output rule.
Fewest Coins | [FewestCoins](http://localhost:8000/#/p/FewestCoins) | [Minimum-cost DP](https://usaco.guide/gold/knapsack) | NCCoinChange | Practice the minimum-cost dp variation with a different input or output rule.
Tug of War | [TugOfWar](http://localhost:8000/#/p/TugOfWar) | [Subset reachability](https://usaco.guide/gold/knapsack) | NCPartitionEqualSubsetSum | Practice the subset reachability variation with a different input or output rule.
Treasure Walk | [TreasureWalk](http://localhost:8000/#/p/TreasureWalk) | [Grid DP](https://usaco.guide/gold/paths-grids) | NCCountPaths | Practice the grid dp variation with a different input or output rule.
Typo Fixer | [TypoFixer](http://localhost:8000/#/p/TypoFixer) | [Edit distance](https://usaco.guide/gold/paths-grids) | NCEditDistance | Practice the edit distance variation with a different input or output rule.
Level Routes | [GameRoutes](http://localhost:8000/#/p/GameRoutes) | [Topological Sort](https://usaco.guide/gold/toposort) | CoursePlanner,NCClimbingStairs | Accumulate path counts in dependency order.
Scenic Flights | [LongestFlight](http://localhost:8000/#/p/LongestFlight) | [Topological Sort](https://usaco.guide/gold/toposort) | CoursePlanner,NCCountPaths | Reconstruct a longest path on a DAG.
Build Pipeline | [ProjectTime](http://localhost:8000/#/p/ProjectTime) | [Topological Sort](https://usaco.guide/gold/toposort) | CoursePlanner | Propagate earliest finish times through dependencies.
Ordered Change | [OrderedChange](http://localhost:8000/#/p/OrderedChange) | [Knapsack DP](https://usaco.guide/gold/knapsack) | ChangeCombinations | Reverse loop order to count ordered sequences.
Coin Line Duel | [CoinLineDuel](http://localhost:8000/#/p/CoinLineDuel) | [Range DP](https://usaco.guide/gold/dp-ranges) | CommonThread | Define the score difference for a shrinking interval.
Nesting Boxes | [NestingBoxes](http://localhost:8000/#/p/NestingBoxes) | [Longest Increasing Subsequence](https://usaco.guide/gold/lis) | RisingPrices | Sort equal widths carefully before finding a subsequence.
Contract Picker | [ContractPicker](http://localhost:8000/#/p/ContractPicker) | [Binary Search)](https://usaco.guide/gold/intro-dp) | FilmFestival,LampPosts | Combine scheduling with a search for the previous compatible job.
Min Cost Climbing Stairs | [NCMinCostClimbingStairs](http://localhost:8000/#/p/NCMinCostClimbingStairs) | [1-D Dynamic Programming](https://usaco.guide/gold/intro-dp) | - | Additional practice in 1-d dynamic programming with Min Cost Climbing Stairs.
House Robber II | [NCHouseRobberIi](http://localhost:8000/#/p/NCHouseRobberIi) | [1-D Dynamic Programming](https://usaco.guide/gold/intro-dp) | - | Additional practice in 1-d dynamic programming with House Robber II.
Longest Palindromic Substring | [NCLongestPalindromicSubstring](http://localhost:8000/#/p/NCLongestPalindromicSubstring) | [1-D Dynamic Programming](https://usaco.guide/gold/intro-dp) | - | Additional practice in 1-d dynamic programming with Longest Palindromic Substring.
Palindromic Substrings | [NCPalindromicSubstrings](http://localhost:8000/#/p/NCPalindromicSubstrings) | [1-D Dynamic Programming](https://usaco.guide/gold/intro-dp) | - | Additional practice in 1-d dynamic programming with Palindromic Substrings.
Maximum Product Subarray | [NCMaximumProductSubarray](http://localhost:8000/#/p/NCMaximumProductSubarray) | [1-D Dynamic Programming](https://usaco.guide/gold/intro-dp) | - | Additional practice in 1-d dynamic programming with Maximum Product Subarray.
Longest Increasing Subsequence | [NCLongestIncreasingSubsequence](http://localhost:8000/#/p/NCLongestIncreasingSubsequence) | [1-D Dynamic Programming](https://usaco.guide/gold/lis) | - | Additional practice in 1-d dynamic programming with Longest Increasing Subsequence.
Best Time to Buy and Sell Stock with Cooldown | [NCBuyAndSellCryptoWithCooldown](http://localhost:8000/#/p/NCBuyAndSellCryptoWithCooldown) | [2-D Dynamic Programming](https://usaco.guide/gold/intro-dp) | - | Additional practice in 2-d dynamic programming with Best Time to Buy and Sell Stock with Cooldown.
Coin Change II | [NCCoinChangeIi](http://localhost:8000/#/p/NCCoinChangeIi) | [2-D Dynamic Programming](https://usaco.guide/gold/knapsack) | - | Additional practice in 2-d dynamic programming with Coin Change II.
Target Sum | [NCTargetSum](http://localhost:8000/#/p/NCTargetSum) | [2-D Dynamic Programming](https://usaco.guide/gold/knapsack) | - | Additional practice in 2-d dynamic programming with Target Sum.
Interleaving String | [NCInterleavingString](http://localhost:8000/#/p/NCInterleavingString) | [2-D Dynamic Programming](https://usaco.guide/gold/intro-dp) | - | Additional practice in 2-d dynamic programming with Interleaving String.
Longest Increasing Path in a Matrix | [NCLongestIncreasingPathInMatrix](http://localhost:8000/#/p/NCLongestIncreasingPathInMatrix) | [2-D Dynamic Programming](https://usaco.guide/gold/toposort) | - | Additional practice in 2-d dynamic programming with Longest Increasing Path in a Matrix.
Distinct Subsequences | [NCCountSubsequences](http://localhost:8000/#/p/NCCountSubsequences) | [2-D Dynamic Programming](https://usaco.guide/gold/intro-dp) | - | Additional practice in 2-d dynamic programming with Distinct Subsequences.

## Extra

### 1. Arrays & Hashing (32)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Scenic Run | [ScenicRun](http://localhost:8000/#/p/ScenicRun) | [Range counting](https://usaco.guide/silver/prefix-sums) | - | Adds specialized transformations beyond basic prefix queries.
Layered Updates | [LayeredUpdates](http://localhost:8000/#/p/LayeredUpdates) | [Range counting](https://usaco.guide/silver/more-prefix-sums) | - | Adds specialized transformations beyond basic prefix queries.
Paint Layers | [PaintLayers](http://localhost:8000/#/p/PaintLayers) | [Range counting](https://usaco.guide/silver/more-prefix-sums) | - | Adds specialized transformations beyond basic prefix queries.
Prefix Sets | [PrefixSetEquality](http://localhost:8000/#/p/PrefixSetEquality) | [Range counting](https://usaco.guide/gold/hashing) | - | Adds specialized transformations beyond basic prefix queries.
Sparse Range Sums | [StaticRangeQueries](http://localhost:8000/#/p/StaticRangeQueries) | [Range counting](https://usaco.guide/silver/sorting-custom) | - | Adds specialized transformations beyond basic prefix queries.
Fenced Herds | [RectangularPasture](http://localhost:8000/#/p/RectangularPasture) | [Range counting](https://usaco.guide/silver/sorting-custom) | - | Adds specialized transformations beyond basic prefix queries.
Zero Triples | [ZeroTriples](http://localhost:8000/#/p/ZeroTriples) | [Range counting](https://usaco.guide/gold/hashmaps) | - | Adds specialized transformations beyond basic prefix queries.
Best Bit Subsequence | [BestSubsequence](http://localhost:8000/#/p/BestSubsequence) | [Range counting](https://usaco.guide/gold/modular) | - | Adds specialized transformations beyond basic prefix queries.
Divisor Counts | [DivisorCounts](http://localhost:8000/#/p/DivisorCounts) | [Number theory and counting](https://usaco.guide/gold/divisibility) | - | Depends on a specialized arithmetic identity or counting argument.
Choose Queries | [BinomialQueries](http://localhost:8000/#/p/BinomialQueries) | [Number theory and counting](https://usaco.guide/gold/combo) | - | Depends on a specialized arithmetic identity or counting argument.
Totient Queries | [TotientQueries](http://localhost:8000/#/p/TotientQueries) | [Number theory and counting](https://usaco.guide/gold/divisibility) | - | Depends on a specialized arithmetic identity or counting argument.
Sharing Apples | [DistributingApples](http://localhost:8000/#/p/DistributingApples) | [Number theory and counting](https://usaco.guide/gold/combo) | - | Depends on a specialized arithmetic identity or counting argument.
Derangements | [Derangements](http://localhost:8000/#/p/Derangements) | [Number theory and counting](https://usaco.guide/gold/combo) | - | Depends on a specialized arithmetic identity or counting argument.
Arrangement Count | [ArrangementCount](http://localhost:8000/#/p/ArrangementCount) | [Number theory and counting](https://usaco.guide/gold/combo) | - | Depends on a specialized arithmetic identity or counting argument.
Prime Multiples | [PrimeMultiples](http://localhost:8000/#/p/PrimeMultiples) | [Number theory and counting](https://usaco.guide/silver/intro-bitwise) | - | Depends on a specialized arithmetic identity or counting argument.
Best Pair GCD | [BestPairGcd](http://localhost:8000/#/p/BestPairGcd) | [Number theory and counting](https://usaco.guide/gold/divisibility) | - | Depends on a specialized arithmetic identity or counting argument.
Exponent Tower | [ExponentTower](http://localhost:8000/#/p/ExponentTower) | [Number theory and counting](https://usaco.guide/gold/modular) | - | Depends on a specialized arithmetic identity or counting argument.
Shuffle Rounds | [PermutationRounds](http://localhost:8000/#/p/PermutationRounds) | [Number theory and counting](https://usaco.guide/gold/divisibility) | - | Depends on a specialized arithmetic identity or counting argument.
Shared Factor Pairs | [NonCoprimePairs](http://localhost:8000/#/p/NonCoprimePairs) | [Number theory and counting](https://usaco.guide/gold/divisibility) | - | Depends on a specialized arithmetic identity or counting argument.
GCD by Window Size | [MaxGcdBySize](http://localhost:8000/#/p/MaxGcdBySize) | [Number theory and counting](https://usaco.guide/gold/divisibility) | - | Depends on a specialized arithmetic identity or counting argument.
Coverage Components | [SegmentComponents](http://localhost:8000/#/p/SegmentComponents) | [Number theory and counting](https://usaco.guide/gold/combo) | - | Depends on a specialized arithmetic identity or counting argument.
GCD Sum | [GcdSum](http://localhost:8000/#/p/GcdSum) | [Number theory and counting](https://usaco.guide/gold/divisibility) | - | Depends on a specialized arithmetic identity or counting argument.
Divisor Sum of a Power | [DivisorSumPower](http://localhost:8000/#/p/DivisorSumPower) | [Number theory and counting](https://usaco.guide/gold/modular) | - | Depends on a specialized arithmetic identity or counting argument.
Divisor Analysis | [DivisorAnalysis](http://localhost:8000/#/p/DivisorAnalysis) | [Number theory and counting](https://usaco.guide/gold/modular) | - | Depends on a specialized arithmetic identity or counting argument.
Mixing Milk | [MixingMilk](http://localhost:8000/#/p/MixingMilk) | [Simulation](https://usaco.guide/bronze/simulation) | - | Adds bookkeeping after the basic array scan.
Speeding Ticket | [SpeedingTicket](http://localhost:8000/#/p/SpeedingTicket) | [Simulation](https://usaco.guide/bronze/simulation) | - | Adds bookkeeping after the basic array scan.
Bubble Sort Report | [BubbleSortStats](http://localhost:8000/#/p/BubbleSortStats) | [Simulation](https://usaco.guide/bronze/intro-sorting) | - | Adds bookkeeping after the basic array scan.
Out of Place | [OutOfPlace](http://localhost:8000/#/p/OutOfPlace) | [Simulation](https://usaco.guide/bronze/intro-greedy) | - | Adds bookkeeping after the basic array scan.
Odd Genome Out | [OddOneOut](http://localhost:8000/#/p/OddOneOut) | [String algorithms](https://usaco.guide/gold/hashing) | - | Uses a specialized string comparison technique.
Smallest Rotation | [SmallestRotation](http://localhost:8000/#/p/SmallestRotation) | [String algorithms](https://usaco.guide/gold/hashing) | - | Uses a specialized string comparison technique.
Sum of Two Integers | [NCSumOfTwoIntegers](http://localhost:8000/#/p/NCSumOfTwoIntegers) | [Bit Manipulation](https://usaco.guide/silver/intro-bitwise) | - | Advanced exercise in bit manipulation with Sum of Two Integers.
Detect Squares | [NCCountSquares](http://localhost:8000/#/p/NCCountSquares) | [Math & Geometry](https://usaco.guide/bronze/rect-geo) | - | Advanced exercise in math & geometry with Detect Squares.

### 2. Two Pointers, Sliding Window & Binary Search (7)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Block Towers | [SkylineTowers](http://localhost:8000/#/p/SkylineTowers) | [Ordered search](https://usaco.guide/gold/intro-sorted-sets) | - | Adds a problem-specific objective to boundary search.
Depot Placement | [HaybaleDistribution](http://localhost:8000/#/p/HaybaleDistribution) | [Ordered search](https://usaco.guide/gold/ternary-search) | - | Adds a problem-specific objective to boundary search.
Windy Voyage | [WindyVoyage](http://localhost:8000/#/p/WindyVoyage) | [Ordered search](https://usaco.guide/silver/binary-search) | - | Adds a problem-specific objective to boundary search.
Residue Alignment | [ResidueAlign](http://localhost:8000/#/p/ResidueAlign) | [Ordered search](https://usaco.guide/silver/prefix-sums) | - | Adds a problem-specific objective to boundary search.
Checkup Reversals | [CowCheckups](http://localhost:8000/#/p/CowCheckups) | [Split and scan](https://usaco.guide/bronze/intro-complete) | - | Adds a specialized geometric or reversal argument.
Splitting the Field | [SplittingField](http://localhost:8000/#/p/SplittingField) | [Split and scan](https://usaco.guide/silver/sorting-custom) | - | Adds a specialized geometric or reversal argument.
Median of Two Sorted Arrays | [NCMedianOfTwoSortedArrays](http://localhost:8000/#/p/NCMedianOfTwoSortedArrays) | [Binary Search](https://usaco.guide/silver/binary-search-sorted-array) | - | Advanced exercise in binary search with Median of Two Sorted Arrays.

### 3. Linked Lists, Stacks & Queues (10)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Street Lights | [StreetLights](http://localhost:8000/#/p/StreetLights) | [Dynamic queries](https://usaco.guide/gold/intro-sorted-sets) | - | Requires specialized update machinery beyond basic stacks and queues.
Live Scoreboard | [LiveScoreboard](http://localhost:8000/#/p/LiveScoreboard) | [Dynamic queries](https://usaco.guide/gold/PURS) | - | Requires specialized update machinery beyond basic stacks and queues.
Bulk Discounts | [BulkDiscounts](http://localhost:8000/#/p/BulkDiscounts) | [Dynamic queries](https://usaco.guide/gold/PURS) | - | Requires specialized update machinery beyond basic stacks and queues.
Price Tracker | [PriceTracker](http://localhost:8000/#/p/PriceTracker) | [Dynamic queries](https://usaco.guide/gold/PURS) | - | Requires specialized update machinery beyond basic stacks and queues.
Later Underdogs | [SmallerAfter](http://localhost:8000/#/p/SmallerAfter) | [Dynamic queries](https://usaco.guide/gold/PURS) | - | Requires specialized update machinery beyond basic stacks and queues.
Distinct in Range | [DistinctQueries](http://localhost:8000/#/p/DistinctQueries) | [Dynamic queries](https://usaco.guide/gold/PURS) | - | Requires specialized update machinery beyond basic stacks and queues.
Bit Runs | [BitRuns](http://localhost:8000/#/p/BitRuns) | [Dynamic queries](https://usaco.guide/gold/intro-sorted-sets) | - | Requires specialized update machinery beyond basic stacks and queues.
Snow Boots | [SnowBoots](http://localhost:8000/#/p/SnowBoots) | [Dynamic queries](https://usaco.guide/gold/intro-sorted-sets) | - | Requires specialized update machinery beyond basic stacks and queues.
Function Queue | [QueueComposite](http://localhost:8000/#/p/QueueComposite) | [Dynamic queries](https://usaco.guide/gold/sliding-window) | - | Requires specialized update machinery beyond basic stacks and queues.
Reverse Nodes in K Group | [NCReverseNodesInKGroup](http://localhost:8000/#/p/NCReverseNodesInKGroup) | [Linked List](https://usaco.guide/bronze/simulation) | - | Advanced exercise in linked list with Reverse Nodes in K Group.

### 4. Trees, BSTs & Tries (10)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Taste Route | [TasteRoute](http://localhost:8000/#/p/TasteRoute) | [Tree extensions](https://usaco.guide/silver/intro-tree) | - | Combines tree traversal with path processing or a second optimization.
Buddy Pairs | [TreeMatching](http://localhost:8000/#/p/TreeMatching) | [Tree extensions](https://usaco.guide/gold/dp-trees) | - | Combines tree traversal with path processing or a second optimization.
Total Commute in a Tree Network | [SumDistances](http://localhost:8000/#/p/SumDistances) | [Tree extensions](https://usaco.guide/gold/all-roots) | - | Combines tree traversal with path processing or a second optimization.
Changing Road Lengths | [TreeEdgeUpdates](http://localhost:8000/#/p/TreeEdgeUpdates) | [Tree extensions](https://usaco.guide/gold/lca-euler) | - | Combines tree traversal with path processing or a second optimization.
Connected Paintings | [ConnectedPaintings](http://localhost:8000/#/p/ConnectedPaintings) | [Tree extensions](https://usaco.guide/gold/all-roots) | - | Combines tree traversal with path processing or a second optimization.
Subtree Totals | [SubtreeQueries](http://localhost:8000/#/p/SubtreeQueries) | [Tree extensions](https://usaco.guide/gold/tree-euler) | - | Combines tree traversal with path processing or a second optimization.
Patrol Shortcuts | [PatrolRoads](http://localhost:8000/#/p/PatrolRoads) | [Tree extensions](https://usaco.guide/silver/intro-tree) | - | Combines tree traversal with path processing or a second optimization.
Training Routes | [TrainingRoutes](http://localhost:8000/#/p/TrainingRoutes) | [Tree extensions](https://usaco.guide/gold/dp-bitmasks) | - | Combines tree traversal with path processing or a second optimization.
Serialize and Deserialize Binary Tree | [NCSerializeAndDeserializeBinaryTree](http://localhost:8000/#/p/NCSerializeAndDeserializeBinaryTree) | [Trees](https://usaco.guide/silver/intro-tree) | - | Advanced exercise in trees with Serialize and Deserialize Binary Tree.
Word Search II | [NCSearchForWordIi](http://localhost:8000/#/p/NCSearchForWordIi) | [Tries](https://usaco.guide/silver/intro-tree) | - | Advanced exercise in tries with Word Search II.

### 5. Backtracking (16)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Blocked Billboards | [BlockedBillboard](http://localhost:8000/#/p/BlockedBillboard) | [Case enumeration](https://usaco.guide/bronze/rect-geo) | - | Most of the work is specific to the puzzle constraints.
Consistent Rankings | [CowGymnastics](http://localhost:8000/#/p/CowGymnastics) | [Case enumeration](https://usaco.guide/bronze/intro-complete) | - | Most of the work is specific to the puzzle constraints.
Crossing Paths | [CrossingPairs](http://localhost:8000/#/p/CrossingPairs) | [Case enumeration](https://usaco.guide/bronze/intro-complete) | - | Most of the work is specific to the puzzle constraints.
Sleepy Herding | [SleepyHerding](http://localhost:8000/#/p/SleepyHerding) | [Case enumeration](https://usaco.guide/bronze/ad-hoc) | - | Most of the work is specific to the puzzle constraints.
Kayak Pairs | [Kayaking](http://localhost:8000/#/p/Kayaking) | [Case enumeration](https://usaco.guide/bronze/intro-sorting) | - | Most of the work is specific to the puzzle constraints.
Photo Lineup | [PhotoLineup](http://localhost:8000/#/p/PhotoLineup) | [Case enumeration](https://usaco.guide/bronze/intro-greedy) | - | Most of the work is specific to the puzzle constraints.
Load Balancing | [LoadBalancing](http://localhost:8000/#/p/LoadBalancing) | [Case enumeration](https://usaco.guide/bronze/intro-complete) | - | Most of the work is specific to the puzzle constraints.
Tarp Cover | [BlockedBillboard2](http://localhost:8000/#/p/BlockedBillboard2) | [Case enumeration](https://usaco.guide/bronze/rect-geo) | - | Most of the work is specific to the puzzle constraints.
Genome Triples | [GenomeTriples](http://localhost:8000/#/p/GenomeTriples) | [Case enumeration](https://usaco.guide/bronze/intro-complete) | - | Most of the work is specific to the puzzle constraints.
Even Logs | [SleepingInClass](http://localhost:8000/#/p/SleepingInClass) | [Case enumeration](https://usaco.guide/bronze/intro-complete) | - | Most of the work is specific to the puzzle constraints.
Three Logos | [ThreeLogos](http://localhost:8000/#/p/ThreeLogos) | [Case enumeration](https://usaco.guide/bronze/complete-rec) | - | Most of the work is specific to the puzzle constraints.
Race Finish | [RaceFinish](http://localhost:8000/#/p/RaceFinish) | [Case enumeration](https://usaco.guide/bronze/intro-greedy) | - | Most of the work is specific to the puzzle constraints.
Contact Tracing | [ContactTracing](http://localhost:8000/#/p/ContactTracing) | [Case enumeration](https://usaco.guide/bronze/intro-complete) | - | Most of the work is specific to the puzzle constraints.
Two-Color Patches | [WheresBessie](http://localhost:8000/#/p/WheresBessie) | [Case enumeration](https://usaco.guide/silver/flood-fill) | - | Most of the work is specific to the puzzle constraints.
XOR Paths | [XorPaths](http://localhost:8000/#/p/XorPaths) | [Meet in the middle](https://usaco.guide/gold/meet-in-the-middle) | - | Splits exponential enumeration into two half searches.
Subset Count | [SubsetCount](http://localhost:8000/#/p/SubsetCount) | [Meet in the middle](https://usaco.guide/gold/meet-in-the-middle) | - | Splits exponential enumeration into two half searches.

### 6. Graphs & Graph Traversal (22)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Blame Game | [DoubleVisit](http://localhost:8000/#/p/DoubleVisit) | [Functional graphs](https://usaco.guide/silver/func-graphs) | - | Relies on exactly one outgoing edge per node.
Portal Loops | [PlanetCycles](http://localhost:8000/#/p/PlanetCycles) | [Functional graphs](https://usaco.guide/silver/func-graphs) | - | Relies on exactly one outgoing edge per node.
Herd Fence | [HerdFence](http://localhost:8000/#/p/HerdFence) | [Connectivity extensions](https://usaco.guide/silver/graph-traversal) | - | Adds a specialized component rule or offline processing.
Fenced Fields | [FencedFields](http://localhost:8000/#/p/FencedFields) | [Connectivity extensions](https://usaco.guide/silver/flood-fill) | - | Adds a specialized component rule or offline processing.
Portal Sort | [PortalSort](http://localhost:8000/#/p/PortalSort) | [Connectivity extensions](https://usaco.guide/gold/dsu) | - | Adds a specialized component rule or offline processing.
Video Recommendations | [VideoRecs](http://localhost:8000/#/p/VideoRecs) | [Connectivity extensions](https://usaco.guide/gold/dsu) | - | Adds a specialized component rule or offline processing.
Milk Factory | [MilkFactory](http://localhost:8000/#/p/MilkFactory) | [Connectivity extensions](https://usaco.guide/bronze/intro-graphs) | - | Adds a specialized component rule or offline processing.
Forest Components | [ForestComponents](http://localhost:8000/#/p/ForestComponents) | [Connectivity extensions](https://usaco.guide/silver/more-prefix-sums) | - | Adds a specialized component rule or offline processing.
Favorite Colors | [FavoriteColors](http://localhost:8000/#/p/FavoriteColors) | [Connectivity extensions](https://usaco.guide/gold/dsu) | - | Adds a specialized component rule or offline processing.
Priority Courses | [PriorityCourses](http://localhost:8000/#/p/PriorityCourses) | [Constrained ordering](https://usaco.guide/gold/toposort) | - | Requires an additional ordering objective beyond feasibility.
Ranged Ordering | [RangedTopoSort](http://localhost:8000/#/p/RangedTopoSort) | [Constrained ordering](https://usaco.guide/gold/toposort) | - | Requires an additional ordering objective beyond feasibility.
Shortest Loop | [GraphGirth](http://localhost:8000/#/p/GraphGirth) | [Graph extensions](https://usaco.guide/gold/unweighted-shortest-paths) | - | Adds specialized edge rules or a larger search state.
Route Investigation | [RouteInvestigation](http://localhost:8000/#/p/RouteInvestigation) | [Graph extensions](https://usaco.guide/gold/shortest-paths) | - | Adds specialized edge rules or a larger search state.
Laser Relay | [LaserRelay](http://localhost:8000/#/p/LaserRelay) | [Graph extensions](https://usaco.guide/gold/unweighted-shortest-paths) | - | Adds specialized edge rules or a larger search state.
Small Digit Sum Multiple | [SmallMultiple](http://localhost:8000/#/p/SmallMultiple) | [Graph extensions](https://usaco.guide/gold/unweighted-shortest-paths) | - | Adds specialized edge rules or a larger search state.
Even Outflows | [EvenOutdegree](http://localhost:8000/#/p/EvenOutdegree) | [Graph extensions](https://usaco.guide/silver/intro-tree) | - | Adds specialized edge rules or a larger search state.
Palindrome Walk | [PalindromeWalk](http://localhost:8000/#/p/PalindromeWalk) | [Graph extensions](https://usaco.guide/gold/unweighted-shortest-paths) | - | Adds specialized edge rules or a larger search state.
Commuter Pass | [CommuterPass](http://localhost:8000/#/p/CommuterPass) | [Graph extensions](https://usaco.guide/gold/shortest-paths) | - | Adds specialized edge rules or a larger search state.
Detour Costs | [DetourCosts](http://localhost:8000/#/p/DetourCosts) | [Graph extensions](https://usaco.guide/gold/shortest-paths) | - | Adds specialized edge rules or a larger search state.
Recolor Robot | [RecolorRobot](http://localhost:8000/#/p/RecolorRobot) | [Graph extensions](https://usaco.guide/gold/shortest-paths) | - | Adds specialized edge rules or a larger search state.
Reconstruct Itinerary | [NCReconstructFlightPath](http://localhost:8000/#/p/NCReconstructFlightPath) | [Advanced Graphs](https://usaco.guide/gold/shortest-paths) | - | Advanced exercise in advanced graphs with Reconstruct Itinerary.
Alien Dictionary | [NCForeignDictionary](http://localhost:8000/#/p/NCForeignDictionary) | [Advanced Graphs](https://usaco.guide/gold/toposort) | - | Advanced exercise in advanced graphs with Alien Dictionary.

### 7. Heaps, Intervals & Greedy Algorithms (9)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Dairy Decisions | [DairyDecisions](http://localhost:8000/#/p/DairyDecisions) | [Greedy extensions](https://usaco.guide/silver/sorting-custom) | - | Needs a problem-specific exchange argument or matching rule.
High-Low Showdown | [HighLow](http://localhost:8000/#/p/HighLow) | [Greedy extensions](https://usaco.guide/silver/greedy-sorting) | - | Needs a problem-specific exchange argument or matching rule.
Locker Assignment | [PackingRanges](http://localhost:8000/#/p/PackingRanges) | [Greedy extensions](https://usaco.guide/silver/priority-queues) | - | Needs a problem-specific exchange argument or matching rule.
Sushi Belt | [SushiBelt](http://localhost:8000/#/p/SushiBelt) | [Greedy extensions](https://usaco.guide/silver/priority-queues) | - | Needs a problem-specific exchange argument or matching rule.
Selective Logging | [Deforestation](http://localhost:8000/#/p/Deforestation) | [Greedy extensions](https://usaco.guide/silver/priority-queues) | - | Needs a problem-specific exchange argument or matching rule.
Survival of the Smallest | [SurvivalWeakest](http://localhost:8000/#/p/SurvivalWeakest) | [Greedy extensions](https://usaco.guide/silver/priority-queues) | - | Needs a problem-specific exchange argument or matching rule.
Candy Carts | [CandyCarts](http://localhost:8000/#/p/CandyCarts) | [Greedy extensions](https://usaco.guide/gold/lis) | - | Needs a problem-specific exchange argument or matching rule.
Design Twitter | [NCDesignTwitterFeed](http://localhost:8000/#/p/NCDesignTwitterFeed) | [Heap / Priority Queue](https://usaco.guide/silver/priority-queues) | - | Advanced exercise in heap / priority queue with Design Twitter.
Minimum Interval to Include Each Query | [NCMinimumIntervalIncludingQuery](http://localhost:8000/#/p/NCMinimumIntervalIncludingQuery) | [Intervals](https://usaco.guide/silver/priority-queues) | - | Advanced exercise in intervals with Minimum Interval to Include Each Query.

### 8. Dynamic Programming (13)

Problem | ID | Pattern | Prerequisites | Reason
---|---|---|---|---
Matching Playlists | [MatchingPlaylists](http://localhost:8000/#/p/MatchingPlaylists) | [Advanced DP](https://usaco.guide/gold/lis) | - | Adds state dimensions or an optimization beyond the first DP pass.
Profit Tour | [ProfitTour](http://localhost:8000/#/p/ProfitTour) | [Advanced DP](https://usaco.guide/gold/intro-dp) | - | Adds state dimensions or an optimization beyond the first DP pass.
Grand Tour | [GrandTour](http://localhost:8000/#/p/GrandTour) | [Advanced DP](https://usaco.guide/gold/dp-bitmasks) | - | Adds state dimensions or an optimization beyond the first DP pass.
Digit Sum Range | [DigitSumRange](http://localhost:8000/#/p/DigitSumRange) | [Advanced DP](https://usaco.guide/gold/digit-dp) | - | Adds state dimensions or an optimization beyond the first DP pass.
Wire Layers | [WireLayers](http://localhost:8000/#/p/WireLayers) | [Advanced DP](https://usaco.guide/gold/lis) | - | Adds state dimensions or an optimization beyond the first DP pass.
Skyline Photos | [SkylinePhoto](http://localhost:8000/#/p/SkylinePhoto) | [Advanced DP](https://usaco.guide/gold/stacks) | - | Adds state dimensions or an optimization beyond the first DP pass.
Circular Barn Doors | [CircularBarn](http://localhost:8000/#/p/CircularBarn) | [Advanced DP](https://usaco.guide/gold/intro-dp) | - | Adds state dimensions or an optimization beyond the first DP pass.
Pair Cancellation | [PairCancellation](http://localhost:8000/#/p/PairCancellation) | [Advanced DP](https://usaco.guide/gold/dp-ranges) | - | Adds state dimensions or an optimization beyond the first DP pass.
Quantum Paths | [QuantumPaths](http://localhost:8000/#/p/QuantumPaths) | [Advanced DP](https://usaco.guide/gold/toposort) | - | Adds state dimensions or an optimization beyond the first DP pass.
Piling Digits | [PilingPapers](http://localhost:8000/#/p/PilingPapers) | [Advanced DP](https://usaco.guide/gold/digit-dp) | - | Adds state dimensions or an optimization beyond the first DP pass.
Level Blockers | [LevelBlockers](http://localhost:8000/#/p/LevelBlockers) | [Bitmask DP](https://usaco.guide/gold/dp-bitmasks) | - | Combines DFS intervals with a bitmask over depths.
Burst Balloons | [NCBurstBalloons](http://localhost:8000/#/p/NCBurstBalloons) | [2-D Dynamic Programming](https://usaco.guide/gold/dp-ranges) | - | Advanced exercise in 2-d dynamic programming with Burst Balloons.
Regular Expression Matching | [NCRegularExpressionMatching](http://localhost:8000/#/p/NCRegularExpressionMatching) | [2-D Dynamic Programming](https://usaco.guide/gold/intro-dp) | - | Advanced exercise in 2-d dynamic programming with Regular Expression Matching.
