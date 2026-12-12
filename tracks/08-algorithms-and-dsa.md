# Track 08 — Algorithms & Data Structures

> **Muscle group:** the one you train year-round, in small doses, forever.
> **Prereqs:** Python, and a repo called `winter-arc` to put things in.
> **Cadence:** 30–60 minutes most days. One linear path: 13 stages, top to bottom, no skipping, no side quests. It's your daily cardio, not a leg day.

## Why this track

Two separate reasons, and it's worth being honest about both:

1. **It genuinely rewires how you think.** Recognizing that a problem is a graph problem, or
   that a computation has an exploitable overlapping-subproblem structure, is a real and
   transferable skill. Every index, query planner, scheduler, and cache you will ever meet is
   an algorithm and a data structure. This track is why those make sense.
2. **It's the interview filter.** FAANG and FAANG-adjacent interviews test this. Pretending
   otherwise doesn't help you.

The trap is grinding 500 LeetCode problems by pattern-matching and learning nothing. This
track is built to avoid that: **read a little, build it with your own hands, then solve
problems on exactly that structure.** Theory and practice are interleaved in every stage.
You never finish "all the theory" first.

## Sources (these four, plus one article — nothing else)

| Resource | Use it for |
|---|---|
| **[NeetCode 150](https://neetcode.io/roadmap)** | The problem spine. Every problem below, in NeetCode's roadmap order. |
| **[Problem Solving with Algorithms and Data Structures using Python](https://runestone.academy/ns/books/published/pythonds3/index.html)** (Miller & Ranum, free on Runestone Academy, 3rd ed.) | Main text for data structures. Cited below as **Runestone**. |
| **[Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/)** (Jeff Erickson, free PDF, 1st ed. 2019) | Main text for recursion, backtracking, graphs, DP, greedy. Cited below as **Erickson**. |
| **[cp-algorithms.com](https://cp-algorithms.com/)** | Only for gaps: Disjoint Set Union, binary exponentiation, sieve. |
| **[A Graphical Introduction to Dynamic Programming](https://avikdas.com/2019/04/15/a-graphical-introduction-to-dynamic-programming.html)** (Avik Das) | The one extra reading, for Stage 12. |

Text over video, on purpose. The only video in the whole path is one NeetCode explanation in Stage 9.

**Rule:** implement every data structure **from scratch, once**, before you use the library
version in interviews. You are allowed to use the library forever after.

**Where things live in `winter-arc`:**

- Code → `work/08-dsa/` (one file per structure, plus a `test_*.py` next to it. Test against the library version on random input.)
- Notes → `notes/` (short, in your own words. If you can't write it, you don't know it yet.)
- Log → `work/08-dsa/log.md` (one line per problem. See The Method.)

---

## The Method

Applies from day one, to every problem in every stage.

1. Read the problem. Restate it in your own words. State the constraints out loud.
2. **Think for 20–30 minutes before looking at anything.** Brute force first, then optimize.
3. If stuck past 30 min: read the *hint* only, not the solution. Another 15 min.
4. Still stuck: read the solution, then **close it and re-implement from scratch**.
5. Log the problem in `work/08-dsa/log.md`: pattern, what you missed, the key insight.
6. **Re-solve every problem you failed after 7 days, and again after 30.** Spaced repetition is the whole trick.

A log line looks like this:

```
2026-12-03 | Group Anagrams | hashing | FAILED -> sorted key vs count-tuple key | re-solve: 12-10, 01-02
```

Before coding any solution, state its time and space complexity out loud. After coding, check you were right.

## Pacing

- 30–60 minutes most days. Consistency beats intensity.
- Roughly **3–5 months** for all 13 stages.
- **If a stage drags past two weeks, move on and come back later.** Stages build on each other loosely, not tightly. A stuck stage costs more than a skipped one.
- Missed a week? Nothing breaks. Pick up the next unchecked box.

---

## Track Core DSA check box

One box per stage. Tick it only when every box inside that stage is ticked.

- [ ] Stage 1 — Complexity
- [ ] Stage 2 — Hashing
- [ ] Stage 3 — Two pointers & sliding window
- [ ] Stage 4 — Stacks & queues
- [ ] Stage 5 — Binary search
- [ ] Stage 6 — Linked lists
- [ ] Stage 7 — Recursion & trees
- [ ] Stage 8 — Heaps
- [ ] Stage 9 — Tries
- [ ] Stage 10 — Backtracking
- [ ] Stage 11 — Graphs
- [ ] Stage 12 — Dynamic programming
- [ ] Stage 13 — The rest (greedy, intervals, bits, math)

---

## Stage 1 — Complexity

> Learn to count before you try to be fast. Everything after this is "what does it cost?"

### Read
- [x] [Runestone ch. 2, "Algorithm Analysis"](https://runestone.academy/ns/books/published/pythonds3/AlgorithmAnalysis/toctree.html) — §2.2 to §2.7 (What Is Algorithm Analysis, Big O Notation, the anagram example, Performance of Python Data Structures, Lists, Dictionaries)
- [x] Big-O, Big-Θ, Big-Ω. Say precisely what each means, and stop saying "Big-O" when you mean Θ
- [x] Best/average/worst case. Why "average case" needs a stated input distribution
- [x] **Space complexity and recursion stack space.** People forget this one. Read Runestone §4.6, "Stack Frames: Implementing Recursion", for this item only
- [ ] **Amortized analysis** — aggregate, accounting, and potential methods. Read Erickson's lecture note [*Amortized Analysis*](https://jeffe.cs.illinois.edu/teaching/algorithms/notes/09-amortize.pdf) (it lives on the same site as the book; Runestone doesn't cover it). Be able to say why a dynamic array's append is O(1) amortized despite occasional O(n) resizes

### Build
- [ ] **Rep:** dynamic array from scratch in `work/08-dsa/dynamic_array.py`. Back it with a fixed-size `[None] * capacity` list and never call `.append()` on it. Support `append`, `get`, `set`, `pop`, `insert`, and automatic growth
- [ ] **Rep:** count element copies across n appends with growth factor 2 and with 1.5. Print the totals. Explain from your numbers why a geometric factor gives amortized O(1)
- [ ] **Rep:** write `notes/complexity-reference.md`, a table of every structure and operation you use, with time and space for each. Build it yourself, don't copy one. Start with Python `list`, `dict`, `set` and your dynamic array; add a row each time you build something new in later stages

### Solve — Arrays & Hashing (first half, 4 of 9)
- [ ] Contains Duplicate (Easy)
- [ ] Valid Anagram (Easy)
- [ ] Two Sum (Easy)
- [ ] Group Anagrams (Medium)

---

## Stage 2 — Hashing

> The most-used structure in your whole career. Know it down to the collision.

### Read
- [ ] [Runestone ch. 5, "Searching and Sorting"](https://runestone.academy/ns/books/published/pythonds3/SortSearch/Hashing.html) — §5.5 Hashing only (Hash Functions, Collision Resolution, Implementing the Map ADT, Analysis of Hashing)
- [ ] Be able to explain: collision resolution (chaining vs open addressing / linear probing), load factor, resizing, and why the worst case is O(n)

### Build
- [ ] **Rep:** hash table with chaining in `work/08-dsa/hash_table.py`: `put`, `get`, `delete`, resize on load factor. Test against Python's `dict` on random operations
- [ ] **Check:** pass LeetCode "Design HashMap" with your implementation
- [ ] **Rep:** write `notes/hashing.md`: how your table works, what load factor you resize at and why, what makes a bad hash function

### Solve — Arrays & Hashing (second half, 5 of 9)
- [ ] Top K Frequent Elements (Medium)
- [ ] Product of Array Except Self (Medium)
- [ ] Valid Sudoku (Medium)
- [ ] Encode and Decode Strings (Medium)
- [ ] Longest Consecutive Sequence (Medium)

---

## Stage 3 — Two pointers & sliding window

> Pure patterns. Nothing to build, so the log is your notebook.

### Read
*None. Patterns only. Lean on The Method.*

### Build
*None.*

### Solve — Two Pointers (5)
- [ ] Valid Palindrome (Easy)
- [ ] Two Sum II – Input Array Is Sorted (Medium)
- [ ] 3Sum (Medium)
- [ ] Container With Most Water (Medium)
- [ ] Trapping Rain Water (Hard)

### Solve — Sliding Window (6)
- [ ] Best Time to Buy and Sell Stock (Easy)
- [ ] Longest Substring Without Repeating Characters (Medium)
- [ ] Longest Repeating Character Replacement (Medium)
- [ ] Permutation in String (Medium)
- [ ] Minimum Window Substring (Hard)
- [ ] Sliding Window Maximum (Hard)

---

## Stage 4 — Stacks & queues

> Linear structures with rules. The rule is the whole point.

### Read
- [x] [Runestone ch. 3, "Basic Data Structures"](https://runestone.academy/ns/books/published/pythonds3/BasicDS/toctree.html) — stacks half: linear structures, stacks, balanced parentheses, infix/prefix/postfix (conversion + evaluation)
- [ ] [Runestone ch. 3, "Basic Data Structures"](https://runestone.academy/ns/books/published/pythonds3/BasicDS/toctree.html) — queues half: queues (§3.12) and §3.15 to §3.18 (deques, palindrome checker). Skip the Hot Potato and Printing Tasks simulations (§3.13–3.14) unless you want the fun

### Build
- [x] **Rep:** stack in `work/08-dsa/stack.py`
- [ ] **Rep:** queue built from two stacks. State the amortized cost of `dequeue` and why
- [ ] **Rep:** ring buffer (fixed-capacity circular queue). Get the full-vs-empty ambiguity right
- [ ] **Check:** pass LeetCode "Implement Queue using Stacks"
- [ ] **Check:** pass LeetCode "Design Circular Queue"
- [ ] **Rep:** write `notes/stacks-and-queues.md`: what each is for, and the invariant that makes a monotonic stack work

### Solve — Stack (7)
- [ ] Valid Parentheses (Easy)
- [ ] Min Stack (Medium)
- [ ] Evaluate Reverse Polish Notation (Medium)
- [ ] Generate Parentheses (Medium)
- [ ] Daily Temperatures (Medium)
- [ ] Car Fleet (Medium)
- [ ] Largest Rectangle in Histogram (Hard)

---

## Stage 5 — Binary search

> Write it once, correctly, with a template you trust, and never fight off-by-ones again.

### Read
- [ ] [Runestone ch. 5, "Searching and Sorting"](https://runestone.academy/ns/books/published/pythonds3/SortSearch/TheBinarySearch.html) — §5.4 The Binary Search (and its analysis)
- [ ] Understand binary search as "find the first index where a monotonic predicate flips to true". Every variant below is that one idea

### Build
- [ ] **Rep:** implement 4 variants in `work/08-dsa/binary_search.py`: **find**, **lower_bound**, **upper_bound**, and **search-on-the-answer** ("minimum value for which `can_do(x)` is true")
- [ ] **Rep:** add a property-based test with `hypothesis` comparing each variant against a brute-force reference (and against `bisect`)
- [ ] **Rep:** write `notes/binary-search.md`: your one template, its loop invariant, and why it terminates

### Solve — Binary Search (7)
- [ ] Binary Search (Easy)
- [ ] Search a 2D Matrix (Medium)
- [ ] Koko Eating Bananas (Medium)
- [ ] Find Minimum in Rotated Sorted Array (Medium)
- [ ] Search in Rotated Sorted Array (Medium)
- [ ] Time Based Key-Value Store (Medium)
- [ ] Median of Two Sorted Arrays (Hard)

---

## Stage 6 — Linked lists

> Pointer surgery. Rarely the right choice in production. Great for learning to hold references in your head.

### Read
- [ ] [Runestone ch. 3, "Basic Data Structures"](https://runestone.academy/ns/books/published/pythonds3/BasicDS/Lists.html) — §3.19 to §3.23 (Lists, the Unordered List ADT, Implementing an Unordered List: Linked Lists, the Ordered List ADT, Analysis of Linked Lists)

### Build
- [ ] **Rep:** singly linked list in `work/08-dsa/linked_list.py`
- [ ] **Rep:** doubly linked list (with head and tail sentinels)
- [ ] **Rep:** LRU cache from a hash map plus your doubly linked list. `get` and `put` must both be O(1)
- [ ] **Check:** pass LeetCode "Design Linked List"
- [ ] **Check:** pass LeetCode "LRU Cache" (it's also in the Solve list below. Submit once, tick both)
- [ ] **Rep:** write `notes/linked-lists.md`, including a clear-eyed note on why linked lists are rarely the right choice in practice (cache locality), and why the LRU cache needs *doubly* linked

### Solve — Linked List (11)
- [ ] Reverse Linked List (Easy)
- [ ] Merge Two Sorted Lists (Easy)
- [ ] Reorder List (Medium)
- [ ] Remove Nth Node From End of List (Medium)
- [ ] Copy List With Random Pointer (Medium)
- [ ] Add Two Numbers (Medium)
- [ ] Linked List Cycle (Easy)
- [ ] Find the Duplicate Number (Medium)
- [ ] LRU Cache (Medium)
- [ ] Merge K Sorted Lists (Hard)
- [ ] Reverse Nodes in k-Group (Hard)

---

## Stage 7 — Recursion & trees

> Recursion is how you think about trees. Trees are how you think about almost everything else.

### Read
- [ ] [Erickson ch. 1, "Recursion"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
- [ ] [Runestone ch. 6, "Trees and Tree Algorithms"](https://runestone.academy/ns/books/published/pythonds3/Trees/toctree.html) — §6.2 to §6.8 (examples, vocabulary, implementation, nodes and references, tree traversals) and §6.12 to §6.15 (Binary Search Trees, operations, implementation, analysis). Skip §6.9–6.11 (heaps, next stage) and §6.16–6.18 (AVL, see Later)

### Build
- [ ] **Rep:** binary search tree in `work/08-dsa/bst.py`: `insert`, `search`, `delete` (all three delete cases)
- [ ] **Rep:** all four traversals: preorder, inorder, postorder, level-order. Each recursive and iterative (except level-order, which is naturally iterative)
- [ ] **Rep:** write `notes/trees.md`: why a BST degenerates into a linked list, and what recursion depth costs you in stack space

### Solve — Trees (15)
- [ ] Invert Binary Tree (Easy)
- [ ] Maximum Depth of Binary Tree (Easy)
- [ ] Diameter of Binary Tree (Easy)
- [ ] Balanced Binary Tree (Easy)
- [ ] Same Tree (Easy)
- [ ] Subtree of Another Tree (Easy)
- [ ] Lowest Common Ancestor of a Binary Search Tree (Medium)
- [ ] Binary Tree Level Order Traversal (Medium)
- [ ] Binary Tree Right Side View (Medium)
- [ ] Count Good Nodes in Binary Tree (Medium)
- [ ] Validate Binary Search Tree (Medium)
- [ ] Kth Smallest Element in a BST (Medium)
- [ ] Construct Binary Tree from Preorder and Inorder Traversal (Medium)
- [ ] Binary Tree Maximum Path Sum (Hard)
- [ ] Serialize and Deserialize Binary Tree (Hard)

---

## Stage 8 — Heaps

> The structure behind "give me the top K" and "what's next?".

### Read
- [ ] [Runestone ch. 6, "Trees and Tree Algorithms"](https://runestone.academy/ns/books/published/pythonds3/Trees/PriorityQueueswithBinaryHeaps.html) — §6.9 to §6.11 (Priority Queues with Binary Heaps, Binary Heap Operations, Binary Heap Implementation)

### Build
- [ ] **Rep:** binary min-heap in `work/08-dsa/heap.py` on a plain list: `push`, `pop`, `peek`, sift-up, sift-down, and `heapify` in O(n)
- [ ] **Rep:** test it against `heapq` with random push/pop sequences. Both must return the same values in the same order
- [ ] **Rep:** write `notes/heaps.md`: why `heapify` is O(n) and not O(n log n)

### Solve — Heap / Priority Queue (7)
- [ ] Kth Largest Element in a Stream (Easy)
- [ ] Last Stone Weight (Easy)
- [ ] K Closest Points to Origin (Medium)
- [ ] Kth Largest Element in an Array (Medium)
- [ ] Task Scheduler (Medium)
- [ ] Design Twitter (Medium)
- [ ] Find Median from Data Stream (Hard)

---

## Stage 9 — Tries

> A tree where the path *is* the key.

### Read
- [ ] Watch NeetCode's explanation of "Implement Trie (Prefix Tree)" (linked from that problem on neetcode.io). The one video in this track

### Build
- [ ] **Rep:** trie in `work/08-dsa/trie.py`: `insert`, `search`, `starts_with`
- [ ] **Rep:** write `notes/tries.md`: where a trie beats a hash map (and where it loses)

### Solve — Tries (3)
- [ ] Implement Trie (Prefix Tree) (Medium)
- [ ] Design Add and Search Words Data Structure (Medium)
- [ ] Word Search II (Hard)

---

## Stage 10 — Backtracking

> Search the space of choices, and cut branches early.

### Read
- [ ] [Erickson ch. 2, "Backtracking"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/02-backtracking.pdf)
- [ ] Learn **the one template** (choose, explore, un-choose) and the **pruning discipline**. Write both from memory in your log before the first problem

### Build
*None.*

### Solve — Backtracking (9)
- [ ] Subsets (Medium)
- [ ] Combination Sum (Medium)
- [ ] Permutations (Medium)
- [ ] Subsets II (Medium)
- [ ] Combination Sum II (Medium)
- [ ] Word Search (Medium)
- [ ] Palindrome Partitioning (Medium)
- [ ] Letter Combinations of a Phone Number (Medium)
- [ ] N-Queens (Hard)

---

## Stage 11 — Graphs

> Most "hard" problems are graph problems wearing a costume.

### Read
- [ ] [Erickson ch. 5, "Basic Graph Algorithms"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf)
- [ ] [Erickson ch. 6, "Depth-First Search"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf)
- [ ] [cp-algorithms, "Disjoint Set Union"](https://cp-algorithms.com/data_structures/disjoint_set_union.html)
- [ ] Be able to say when adjacency list beats adjacency matrix, and BFS vs DFS for a given problem

### Build
- [ ] **Rep:** union-find (disjoint set union) in `work/08-dsa/union_find.py` with **path compression + union by rank (or size)**
- [ ] **Rep:** write `notes/union-find.md`: what each optimization buys, and the inverse-Ackermann bound in one sentence

### Solve — Graphs (13)
- [ ] Number of Islands (Medium)
- [ ] Clone Graph (Medium)
- [ ] Max Area of Island (Medium)
- [ ] Pacific Atlantic Water Flow (Medium)
- [ ] Surrounded Regions (Medium)
- [ ] Rotting Oranges (Medium)
- [ ] Walls and Gates (Medium)
- [ ] Course Schedule (Medium)
- [ ] Course Schedule II (Medium)
- [ ] Redundant Connection (Medium)
- [ ] Number of Connected Components in an Undirected Graph (Medium)
- [ ] Graph Valid Tree (Medium)
- [ ] Word Ladder (Hard)

### Solve — Advanced Graphs (6)
Read these two chapters first, then solve.
- [ ] [Erickson ch. 7, "Minimum Spanning Trees"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/07-mst.pdf)
- [ ] [Erickson ch. 8, "Shortest Paths"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
- [ ] Reconstruct Itinerary (Hard)
- [ ] Min Cost to Connect All Points (Medium)
- [ ] Network Delay Time (Medium)
- [ ] Swim in Rising Water (Hard)
- [ ] Alien Dictionary (Hard)
- [ ] Cheapest Flights Within K Stops (Medium)

---

## Stage 12 — Dynamic programming

> The wall. Here it becomes a procedure you execute instead.

### Read
- [ ] [Avik Das, "A Graphical Introduction to Dynamic Programming"](https://avikdas.com/2019/04/15/a-graphical-introduction-to-dynamic-programming.html)
- [ ] [Erickson ch. 3, "Dynamic Programming"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/03-dynprog.pdf)
- [ ] The two ingredients: **optimal substructure** + **overlapping subproblems**. Verify both before reaching for DP
- [ ] The procedure: define the state → write the recurrence → identify base cases → decide memo (top-down) or tabulation (bottom-up) → optimize space
- [ ] **Always start top-down recursive + memo.** Convert to bottom-up only if you need to. This is the practical advice that unblocks most people

### Build
- [ ] **Rep:** write a first draft of `notes/dp-framework.md`: your own procedure for attacking an unseen DP problem, in your own words, from the two readings
- [ ] **Rep:** hand-solve Fibonacci and Climbing Stairs three ways: plain recursion, memoized, tabulated. Count the calls in each

### Solve — 1-D Dynamic Programming (12)
- [ ] Climbing Stairs (Easy)
- [ ] Min Cost Climbing Stairs (Easy)
- [ ] House Robber (Medium)
- [ ] House Robber II (Medium)
- [ ] Longest Palindromic Substring (Medium)
- [ ] Palindromic Substrings (Medium)
- [ ] Decode Ways (Medium)
- [ ] Coin Change (Medium)
- [ ] Maximum Product Subarray (Medium)
- [ ] Word Break (Medium)
- [ ] Longest Increasing Subsequence (Medium)
- [ ] Partition Equal Subset Sum (Medium)

### Solve — 2-D Dynamic Programming (11)
- [ ] Unique Paths (Medium)
- [ ] Longest Common Subsequence (Medium)
- [ ] Best Time to Buy and Sell Stock With Cooldown (Medium)
- [ ] Coin Change II (Medium)
- [ ] Target Sum (Medium)
- [ ] Interleaving String (Medium)
- [ ] Longest Increasing Path in a Matrix (Hard)
- [ ] Distinct Subsequences (Hard)
- [ ] Edit Distance (Medium)
- [ ] Burst Balloons (Hard)
- [ ] Regular Expression Matching (Hard)

### Close out
- [ ] **Know why the loop order differs between 0/1 knapsack and unbounded knapsack.** This is the real test. Use Partition Equal Subset Sum (0/1) vs Coin Change II (unbounded) to demonstrate it
- [ ] **Rep:** revise `notes/dp-framework.md` now that you have 23 problems behind you: add the problem shapes you got wrong, and the state-machine pattern from the stock-with-cooldown problem

---

## Stage 13 — The rest

> Greedy, intervals, bits, math. Smaller sections, mixed bag, finish line.

### Read
- [ ] [Erickson ch. 4, "Greedy Algorithms"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)
- [ ] **How to prove a greedy choice is correct (the exchange argument).** Most people use greedy by feel and get burned. Prove it for at least two problems below, in your log

### Build
*None.*

### Solve — Greedy (8)
- [ ] Maximum Subarray (Medium)
- [ ] Jump Game (Medium)
- [ ] Jump Game II (Medium)
- [ ] Gas Station (Medium)
- [ ] Hand of Straights (Medium)
- [ ] Merge Triplets to Form Target Triplet (Medium)
- [ ] Partition Labels (Medium)
- [ ] Valid Parenthesis String (Medium)

### Solve — Intervals (6)
- [ ] Insert Interval (Medium)
- [ ] Merge Intervals (Medium)
- [ ] Non-overlapping Intervals (Medium)
- [ ] Meeting Rooms (Easy)
- [ ] Meeting Rooms II (Medium)
- [ ] Minimum Interval to Include Each Query (Hard)

### Solve — Bit Manipulation (7)
Know cold before you start: XOR tricks, masks, `n & (n - 1)`, subsets via bitmask.
- [ ] Single Number (Easy)
- [ ] Number of 1 Bits (Easy)
- [ ] Counting Bits (Easy)
- [ ] Reverse Bits (Easy)
- [ ] Missing Number (Easy)
- [ ] Sum of Two Integers (Medium)
- [ ] Reverse Integer (Medium)

### Solve — Math & Geometry (8)
Read these two first, then solve. Know cold: GCD/LCM, modular arithmetic, fast exponentiation, primes.
- [ ] [cp-algorithms, "Binary Exponentiation"](https://cp-algorithms.com/algebra/binary-exp.html)
- [ ] [cp-algorithms, "Sieve of Eratosthenes"](https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html)
- [ ] Rotate Image (Medium)
- [ ] Spiral Matrix (Medium)
- [ ] Set Matrix Zeroes (Medium)
- [ ] Happy Number (Easy)
- [ ] Plus One (Easy)
- [ ] Pow(x, n) (Medium)
- [ ] Multiply Strings (Medium)
- [ ] Detect Squares (Medium)

---

## Later (after stage 13)

Everything below is real and worth doing. None of it is on the main path. Come here only
when Stage 13 is ticked. These items fall outside the four-source rule, so when you reach
one, pick a single text for it and stick to it.

### More data structures (implement each from scratch)
- [ ] **Balanced BSTs**: AVL (rotations) and **red-black** (know the invariants and why they're weaker but cheaper). Implement one of them fully. (Runestone §6.16–6.18 covers AVL)
- [ ] **d-ary heap**, and know where a Fibonacci heap matters (and why it rarely does in practice)
- [ ] **Radix tree** (compressed trie)
- [ ] **LFU cache**, after your LRU
- [ ] **Skip list**: the probabilistic alternative to a balanced tree
- [ ] **Bloom filter**: false positives, no false negatives, the math for sizing
- [ ] **B-tree / B+ tree**: node fanout, why disks want high fanout, leaf-linked B+ trees for range scans. Implement one
- [ ] **LSM-tree**: memtable + SSTables + compaction. Implement a toy one

### Sorting and hashing, measured
- [ ] **Rep:** implement mergesort, quicksort (with a sane pivot choice and 3-way partitioning), and heapsort. Benchmark on random, sorted, reverse-sorted, and all-duplicate inputs
- [ ] Know the rest of the sorting zoo: insertion, counting, radix, bucket, and **Timsort** (what Python actually uses and why). Stability, in-place, and the Ω(n log n) comparison lower bound
- [ ] **Rep:** hash table with open addressing (linear probing). Benchmark it against your chained table at load factors 0.5, 0.75, 0.95 and graph it

### Theory deferred from Stage 1
- [ ] Solve recurrences with the recursion-tree method and the **Master Theorem** (all three cases)
- [ ] **Rep:** derive the complexity of mergesort, quicksort (average and worst), binary search, and DFS from their recurrences. By hand, on paper

### Graph algorithms from scratch
- [ ] **Rep:** BFS (incl. multi-source and 0-1 BFS), DFS (recursive and iterative), topological sort (Kahn's and DFS-based)
- [ ] **Rep:** Dijkstra (and why it fails on negative edges), Bellman-Ford (and negative cycle detection), Floyd-Warshall, A\*
- [ ] **Rep:** Kruskal (with your union-find) and Prim
- [ ] Strongly connected components (Kosaraju or Tarjan), bipartite checking

### Advanced paradigms (all from Erickson)
- [ ] [Erickson ch. 9, "All-Pairs Shortest Paths"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/09-apsp.pdf)
- [ ] [Erickson ch. 10, "Maximum Flows & Minimum Cuts"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/10-maxflow.pdf) and [ch. 11, "Applications of Flows and Cuts"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/11-maxflowapps.pdf). Bipartite matching as a flow problem. **Learning to *reduce* a problem to max-flow is the real skill here**
- [ ] [Erickson ch. 12, "NP-Hardness"](https://jeffe.cs.illinois.edu/teaching/algorithms/book/12-nphard.pdf)
- [ ] **Rep:** prove one problem NP-hard by reduction. Once is enough, but do it once
- [ ] What you do when your problem is NP-hard: approximation, heuristics, exact solvers on small inputs, or changing the problem
- [ ] DP beyond NeetCode: interval DP and matrix-chain, tree DP, bitmask DP, and the whole stock-trading family (I, II, III, IV, cooldown, fee) as one state-machine framework

### Algorithms in the wild
Write each up in `notes/algorithms-in-the-wild.md`: what the algorithm is, what problem it solves in a real system, and what breaks without it.
- [ ] **Consistent hashing** for shard routing and caches. Implement it with virtual nodes
- [ ] **HyperLogLog** for cardinality estimation: why `COUNT(DISTINCT)` is expensive and how approximation works
- [ ] **Count-Min Sketch** for heavy hitters
- [ ] **Merkle trees** in version control and anti-entropy
- [ ] **Bloom filters** in storage read paths and CDN caches
- [ ] **LRU / clock-sweep** page replacement in buffer caches
- [ ] **Topological sort** in build systems, task schedulers, and job DAGs
- [ ] **Dynamic programming** in query-optimizer join ordering
- [ ] **Rate limiting algorithms**: token bucket, leaky bucket, sliding window log, sliding window counter. Implement all four

### Code quality under pressure
- [ ] Write solutions that are **readable**: meaningful names, early returns, no cleverness for its own sake
- [ ] Always state the complexity out loud before coding, and verify after
- [ ] **Test your own code before saying "done"**: happy path, empty input, single element, duplicates, negatives, overflow, max constraints
- [ ] **Rep:** record yourself solving a Medium, out loud, in 35 minutes, with no IDE autocomplete. Watch it back. This is uncomfortable and extremely effective

### Interview conditions
- [ ] 10 mock interviews on **Pramp** / **interviewing.io** / with a peer. Real time pressure, real human, talking the whole time
- [ ] Practice the frame: clarify → examples → brute force → optimize → **confirm approach before coding** → code → test → complexity
- [ ] **Practice narrating while coding.** Silent problem solving reads as "stuck" to an interviewer
- [ ] Practice getting stuck gracefully: state what you've tried, state your hypothesis, ask a targeted question
- [ ] Practice taking a hint without deflating
- [ ] 5 sessions of: 2 Mediums in 45 minutes, cold, no hints
- [ ] 3 sessions of: 1 Hard in 45 minutes
- [ ] **Rep:** a full mock loop in one day, 4 × 45-minute technical rounds. Measure your degradation across the day. **Stamina is a real and trainable variable**

### Maintenance mode (forever)
- [ ] 2–3 problems per week, indefinitely. Keep re-solving from `work/08-dsa/log.md` (+7 and +30 days, then quarterly for anything you still miss)
- [ ] Revisit `notes/dp-framework.md` and your weakest patterns every quarter
- [ ] One "algorithms in the wild" writeup per month, from something you ran into at work

---

## Exit criteria for Track 08

- [ ] You implemented every core data structure from scratch
- [ ] You can solve an unseen Medium in 25 minutes, talking the whole time
- [ ] DP is a procedure you execute, not a wall you hit
- [ ] You can state the complexity of anything you write, immediately and correctly

---

## NeetCode 150 count check

All 150 problems appear above, each exactly once, as a checkbox ending in `(Easy)`, `(Medium)` or `(Hard)`.

| NeetCode section | Count | Stage |
|---|---:|---|
| Arrays & Hashing | 9 | 1 (4) + 2 (5) |
| Two Pointers | 5 | 3 |
| Sliding Window | 6 | 3 |
| Stack | 7 | 4 |
| Binary Search | 7 | 5 |
| Linked List | 11 | 6 |
| Trees | 15 | 7 |
| Heap / Priority Queue | 7 | 8 |
| Tries | 3 | 9 |
| Backtracking | 9 | 10 |
| Graphs | 13 | 11 |
| Advanced Graphs | 6 | 11 |
| 1-D Dynamic Programming | 12 | 12 |
| 2-D Dynamic Programming | 11 | 12 |
| Greedy | 8 | 13 |
| Intervals | 6 | 13 |
| Math & Geometry | 8 | 13 |
| Bit Manipulation | 7 | 13 |
| **Total** | **150** | |

Verify it mechanically from the repo root. This should print `150`:

```
grep -cE '^- \[[ xX]\] .*\((Easy|Medium|Hard)\)$' tracks/08-algorithms-and-dsa.md
```
