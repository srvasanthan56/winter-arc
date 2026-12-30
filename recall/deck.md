# Recall deck

Run `python today.py quiz`. Don't read this file top to bottom: reading answers is not recall.

**Add a card** whenever something surprises you. Copy this shape:

```
#### topic-number            (use three #, topic is a short word: dsa, sql, git...)
Q: a question that needs an explanation, not a yes/no
A: the shortest answer you would accept from someone else
Unlock: words copied from a checkbox in tracks/   (optional: hides the card until that box is ticked)
```

Grades go to `history.csv`. A correct card returns after 1, 3, 7, 14, 30, then 60 days. A miss starts over.

---

## Open now: things you have already studied

### dsa-01
Q: "Big-O means worst case." What is wrong with that sentence?
A: They are two separate choices. First pick a case (best, average, worst), which gives you a function T(n). Then bound that function: O is a ceiling, Ω is a floor, Θ is both. You can give an O, Ω or Θ for any of the cases. Example: insertion sort's best case is Θ(n), its worst case is Θ(n²).

### dsa-02
Q: On a Python list, what do pop() and pop(0) cost, and why? What would you use for a queue?
A: pop() is O(1): nothing moves. pop(0) is O(n): every remaining reference shifts one slot left. Use collections.deque, whose popleft() is O(1).

### dsa-03
Q: for i in range(n): l = l + [i]   What is the total cost, and why is l.append(i) different?
A: O(n²). Each + builds a new list and copies all existing elements: 1 + 2 + ... + n. append changes the list in place and is amortized O(1), so the loop is O(n) in total.

### dsa-04
Q: Can you put a list inside a set? A tuple? A tuple that contains a list? Give the rule.
A: No, yes, no. Set elements (and dict keys) must be hashable. The hash decides where the element is stored, so it must not change. Lists are mutable and unhashable, and a tuple is hashable only if everything in it is.

### dsa-05
Q: A recursive tree function allocates nothing. What is its space complexity on a balanced tree, and on a skewed one?
A: O(h), where h is the height, because each pending call holds a stack frame. Balanced: O(log n). Skewed: O(n), and Python raises RecursionError at a depth of about 1000 by default.

### dsa-06
Q: Valid Anagram: give two approaches better than O(n²), with time and space for each.
A: Sort both and compare: O(n log n) time, O(n) space in Python. Count characters: O(n) time, and O(1) space for a fixed alphabet (O(k) for k distinct characters). Check the lengths first in both.

### dsa-07
Q: Evaluate the postfix expression 8 2 3 * - using a stack. Which operand order mistake do people make?
A: 2 * 3 = 6, then 8 - 6 = 2. The FIRST value popped is the RIGHT operand. Swapping them breaks - and / but silently works for + and *.

### dsa-08
Q: Infix to postfix: when an operator arrives, which operators do you pop from the stack first? What about "(" and ")"?
A: Pop while the top has higher precedence, or equal precedence and the incoming operator is left-associative. Then push the new one. "(" is pushed and blocks popping. ")" pops until the matching "(". At the end, pop everything.

### dsa-09
Q: Why is "the average case is O(n log n)" incomplete without one more piece of information?
A: An average is taken over inputs, so you must state the input distribution (or say the algorithm makes the random choices itself). Quicksort with a first-element pivot averages Θ(n log n) on random permutations but is Θ(n²) on already sorted data, which is common in practice.

### dsa-10
Q: Valid Parentheses: name the three different ways the input can be invalid. Which one do people forget?
A: A closer that doesn't match the top of the stack, a closer when the stack is empty, and openers left on the stack at the end. The last one is usually forgotten: return "stack is empty", not True.

### sql-01
Q: Why can you use a SELECT alias in ORDER BY but not in WHERE? Recite the logical order.
A: FROM, WHERE, GROUP BY, HAVING, SELECT, DISTINCT, ORDER BY, LIMIT. WHERE runs before SELECT, so the alias does not exist yet. ORDER BY runs after it.

### sql-02
Q: Superkey, candidate key, primary key: define each in one line.
A: Superkey: any set of columns that is unique. Candidate key: a superkey with no removable column (minimal). Primary key: the one candidate key you chose, also NOT NULL.

### sql-03
Q: What does each step remove: 1NF, 2NF, 3NF?
A: 1NF: non-atomic values and repeating groups. 2NF: partial dependencies, where a non-key column depends on only part of a composite key. 3NF: transitive dependencies, where a non-key column depends on another non-key column. Memory hook: the key, the whole key, and nothing but the key.

### sql-04
Q: What does BCNF demand that 3NF doesn't, and what can you lose by going to BCNF?
A: BCNF: for every non-trivial X -> Y, X must be a superkey. 3NF also allows it if Y is part of some candidate key. Splitting to BCNF can lose dependency preservation: a rule that one table enforced now spans two tables.

### sql-05
Q: You add id SERIAL to a table where title -> artist. Is it normalized now?
A: No. title -> artist still holds, so the artist is still repeated and can still become inconsistent. A surrogate key names rows. It doesn't remove dependencies. You still need a separate table, plus a UNIQUE constraint on the natural key.

### sql-06
Q: R(A,B,C,D,E) with A->B, BC->D, D->E. Find the candidate key and show the closure.
A: {A,C}. A and C never appear on a right side, so every key must contain them. {A,C}+ : add B (A->B), then D (BC->D), then E (D->E) = everything. So AC is the only candidate key.

### sql-07
Q: Two users book seat A2 for show 7 at the same moment. Your app checks "is it free?" and then inserts. What goes wrong, and what is the fix?
A: Both checks run before either insert, so both succeed. That is a race condition (check-then-act). Let the database decide: one row per booked seat with UNIQUE (show_id, seat_id). The second insert fails. An array column of seats cannot enforce this simply.

### sql-08
Q: A dashboard joins 6 normalized tables on every load and is slow. What can you do, and what does it cost?
A: First check the plan and indexes. Then store a precomputed copy: a materialized view, a summary table or a cache. You pay with staleness, slower writes or refreshes, and someone must own keeping the copies consistent. The normalized tables stay the source of truth.

### dist-01
Q: Fault vs failure: define both, and say which one you design for.
A: A fault is one component deviating from its spec. A failure is the whole system no longer providing the service. You can't bring faults to zero, so you design so that faults don't become failures.

### dist-02
Q: Your average latency is 40 ms and users complain. Why might both be true, and what do you measure instead?
A: The average hides the tail: a small share of requests can take seconds. Measure percentiles (p50, p95, p99). The slowest requests often belong to users with the most data, who tend to be the most valuable.

### dist-03
Q: One page calls 100 services in parallel. Each is slow 1% of the time. What fraction of pages is slow?
A: 1 - 0.99^100, about 63%. That is tail latency amplification: the page waits for its slowest call. So a backend's p99 becomes a typical user's experience.

### dist-04
Q: Twitter's home timeline: compare fan-out on write with fan-out on read. Why use both?
A: On write: push each tweet into every follower's cached timeline. Reads are cheap, but a celebrity with millions of followers makes one write explode. On read: merge the followed users' tweets at request time. Hybrid: write fan-out for normal users, read-time merge for celebrities.

### dist-05
Q: Walk one write through an LSM-tree, from arrival to disk. Why is it fast?
A: Append to the WAL on disk, insert into the sorted in-memory memtable, acknowledge. When the memtable fills up, flush it as an immutable SSTable. Compaction merges SSTables in the background. It is fast because the disk writes are sequential, with no in-place updates.

### dist-06
Q: Walk one read through an LSM-tree. What is the worst kind of key to look up?
A: Memtable first, then SSTables from newest to oldest: Bloom filter, then sparse index, then one block. The first match wins because it is the newest. Worst case: a key that doesn't exist, since every level must be ruled out. That is why the Bloom filter is there.

### dist-07
Q: If the memtable is sorted and the WAL is not, why do you need the WAL? When can you delete it?
A: The memtable is in RAM and dies with the process. The WAL is only read after a crash, to rebuild the memtable, so its order doesn't matter. You can drop it once that memtable is safely flushed to an SSTable.

### dist-08
Q: What can a Bloom filter say for certain, and what can it not?
A: "Not present" is certain. "Present" means maybe: false positives happen, false negatives never. So it can skip a disk read safely, but it can never replace one.

### dist-09
Q: Size-tiered vs leveled compaction: which favours writes, which favours reads, and why?
A: Size-tiered merges similar-sized files: less rewriting, so it favours writes, but a key can be in many files and it needs more disk space. Leveled keeps non-overlapping key ranges in each level: fewer files to check, so it favours reads, but data is rewritten more often.

### dist-10
Q: Why can an SSTable use a sparse index when an unsorted log needs every key in memory?
A: Keys are sorted. If grape is at 4096 and orange is at 8192, then lemon can only be between them: jump to 4096 and scan one block. In an unsorted file a missing index entry tells you nothing about where the key is.

### dist-11
Q: You search a 2000-word dictionary for one word, jump to section E, and read 100 entries to find it. What is the read amplification?
A: 100x: data read divided by data wanted (100 entries read for 1 needed). The 2000 total doesn't matter, because you never read it. Same idea: reading a 4 KB page to get 256 bytes is 16x.

### dist-12
Q: Schema-on-read vs schema-on-write: explain it using a new field that old records don't have.
A: On write (relational): the database enforces the structure, so you migrate and possibly backfill. On read (documents): old records stay as they are, and every reader must handle the missing field. The schema still exists. It has just moved into the application code.

### spark-01
Q: 200 partitions, 8 cores in total. How many tasks run at once, and what happens if one partition holds 80% of the data?
A: 8 at once, one task per core, 200 tasks in the stage. With skew, one task runs far longer while the other cores sit idle, so the stage takes as long as that one task. Adding machines doesn't help. You have to split the data better.

### spark-02
Q: Client mode vs cluster mode: where does the driver run, and what happens if you close your laptop?
A: Client: the driver runs on the machine that submitted the job, so closing it kills the job. Cluster: the driver runs inside the cluster, so the job survives. Use client for interactive work and cluster for production jobs.

### git-01
Q: Which two trees does each compare: git diff, git diff --staged, git diff HEAD?
A: git diff: working tree vs index. git diff --staged: index vs HEAD. git diff HEAD: working tree vs HEAD (staged and unstaged together).

### git-02
Q: git reset --soft / --mixed / --hard HEAD~1: what happens to HEAD, the index and your files in each?
A: All three move the branch back one commit. Soft: index and files untouched, so the changes look staged. Mixed (default): the index is reset too, so the changes are unstaged. Hard: files are overwritten too, and uncommitted work is gone.

### git-03
Q: You ran git reset --hard and "lost" three commits. Are they gone? What about your uncommitted edits?
A: The commits are still there, just unreachable. Find them with git reflog, then git reset --hard <sha> or git branch rescue <sha>. They stay until garbage collection (weeks by default). Uncommitted edits that were never staged are really gone.

### git-04
Q: Why do commit SHAs change after a rebase, and what rule follows from that?
A: The SHA is a hash of the commit's content, including its parent. A new parent means a new commit. So don't rebase commits other people have already based work on: their history will no longer match yours.

### linux-01
Q: Why does find . -name *.txt break when the folder contains a.txt and b.txt? Why do quotes fix it?
A: The shell expands the glob before find starts, so find receives: -name a.txt b.txt, and fails with an error. With "*.txt" the shell passes the literal pattern, and find matches it itself. With only one .txt file it "works" but searches for only that name, which is worse.

### linux-02
Q: f="my file.txt". What does rm $f do, and why?
A: It tries to remove two files, "my" and "file.txt". An unquoted variable is split on whitespace after it expands. Write rm "$f". Double quotes still expand the variable but stop the splitting.

### linux-03
Q: You start a job over SSH and need to log out. Compare &, nohup and disown.
A: & only puts it in the background, so it can still be killed by the hangup signal (SIGHUP) when the session ends. nohup, used at the start, makes the command ignore SIGHUP and redirects its output to a file. disown, used afterwards, removes a running job from the shell's list so the shell won't send it SIGHUP.

### cont-01
Q: Container vs virtual machine: what is shared, what is isolated, and what is the security consequence?
A: Containers share the host's kernel and isolate the process view: filesystem, processes, network. VMs each run their own kernel on virtual hardware. Containers start faster and are lighter, but the isolation is weaker: a kernel exploit can reach the host.

### cont-02
Q: You write a file inside a container, then remove the container. Where is the file? What about the image?
A: Gone. It was in the container's writable layer, which is deleted with it. The image is read-only and unchanged. Data that must survive needs a volume or bind mount, like your Postgres -v flag.

---

## Locked: common interview topics that open as you tick them

### dsa-11
Q: Why is appending to a dynamic array O(1) amortized if some appends copy everything? Would growing by +10 slots also work?
A: Doubling means copies total 1 + 2 + 4 + ... < 2n over n appends, so O(1) each on average. Growing by a constant gives n/10 resizes of growing size: O(n²) total, O(n) per append. The growth must be geometric.
Unlock: **Amortized analysis** — aggregate

### dsa-12
Q: When does a hash table lookup become O(n), and what stops it from happening normally?
A: When many keys land in the same bucket, through a bad hash function, hostile keys or no resizing. A good hash plus resizing at a load factor limit keeps chains short, giving expected O(1).
Unlock: collision resolution (chaining vs open addressing

### dsa-13
Q: Queue from two stacks: how does dequeue work, and why is it O(1) amortized?
A: Push onto "in". To dequeue, pop from "out". If "out" is empty, first move everything from "in" to "out", which reverses the order. Each element is moved only once, so n operations cost O(n) in total.
Unlock: queue built from two stacks

### dsa-14
Q: What must be true to binary search on the answer? Give an example.
A: A yes/no check that is monotonic: once it becomes true, it stays true. Example: Koko's eating speed. If speed k finishes in time, every faster speed does too, so search for the first k that works.
Unlock: implement 4 variants

### dsa-15
Q: Why does an LRU cache need both a hash map and a DOUBLY linked list?
A: The map finds the node in O(1). The list keeps the usage order. Moving a node to the front means unlinking it, which needs its previous node: O(1) if doubly linked, O(n) search if singly linked.
Unlock: LRU cache from a hash map

### dsa-16
Q: Top K largest from n items: which heap, what size, what cost? Why is heapify O(n)?
A: A min-heap of size K: O(n log K) time, O(K) space. The root is the weakest of the best K. Heapify is O(n) because most nodes are near the bottom and sift down only a few levels.
Unlock: binary min-heap in

### dsa-17
Q: BFS or DFS: which one finds the shortest path, and under what condition? What do you use otherwise?
A: BFS, when all edges have equal weight. Non-negative weights: Dijkstra. Negative edges: Bellman-Ford. DFS suits reachability, cycle detection and topological order.
Unlock: BFS vs DFS for a given problem

### dsa-18
Q: Name the two ingredients of DP, and the steps for attacking an unseen DP problem.
A: Optimal substructure and overlapping subproblems. Define the state, write the recurrence, find the base cases, memoize top-down, then convert to a table and cut space only if needed.
Unlock: The two ingredients: **optimal substructure**

### sql-09
Q: LEFT JOIN, with a filter on the RIGHT table in WHERE. What silently happens? Where should the filter go?
A: Unmatched rows have NULL there, the comparison is not true, and they are dropped. The LEFT JOIN has become an INNER JOIN. Put the condition in ON to keep the unmatched left rows.
Unlock: Joins: INNER, LEFT, RIGHT, FULL

### sql-10
Q: WHERE id NOT IN (SELECT ...) returns zero rows, although you expect some. Why, and what is the fix?
A: The subquery contains a NULL. id <> NULL is unknown, so the whole condition is never true. Use NOT EXISTS.
Unlock: `NULL` semantics: three-valued logic

### sql-11
Q: Index on (a, b). Which can use it well: WHERE a=1, WHERE b=2, WHERE a=1 AND b>2, WHERE a>1 AND b=2?
A: The first and third work well. b alone can't seek, because entries are sorted by a first. In the last one only a>1 narrows the scan range, and b=2 is just checked along the way. Rule: equality columns first, then the range column.
Unlock: **leftmost prefix rule**

### sql-12
Q: Your query has an index but Postgres does a sequential scan. When is that the right decision?
A: When a large part of the table matches, or the table is small. Many random page reads cost more than one sequential pass. If it is the wrong decision, suspect stale statistics (run ANALYZE) or a function or cast on the column.
Unlock: Know when a seq scan is

### dist-13
Q: B-tree vs LSM-tree: when would you choose each?
A: B-tree: read-heavy, predictable latency, strong transactions (Postgres, InnoDB). Pages are updated in place. LSM: write-heavy (RocksDB, Cassandra). Writes are sequential, but reads may check several files and compaction competes for I/O.
Unlock: **B-trees**: pages, write-ahead log

### dist-14
Q: A user saves their profile, reloads, and sees the old version. What happened? Give two fixes.
A: The read went to a replica that had not caught up (replication lag). They need read-your-own-writes: send that user's reads to the leader for a while after a write, or have the replica wait until it reaches the user's last write position.
Unlock: **Read-your-own-writes**

### dist-15
Q: N=3, W=2, R=2. What does W+R>N give you, and what does it not?
A: Every read set overlaps every write set, so a read normally reaches at least one copy of the latest write, and one node can be down. It doesn't guarantee linearizability: concurrent writes, sloppy quorums and partly failed writes can still show old data.
Unlock: **Leaderless replication** (Dynamo-style)

### dist-16
Q: Why is hash(key) mod N a bad way to assign keys to servers? What does consistent hashing change?
A: Change N and almost every key moves. With consistent hashing only about 1/N of the keys move. Virtual nodes spread them evenly.
Unlock: Why mod-N hashing is wrong

### os-01
Q: Process vs thread: what is shared, what is private, and what happens when one crashes?
A: Threads in a process share its memory and open files, and each has its own stack and registers. Processes have separate address spaces. A crash in one thread normally kills the whole process, while other processes survive.
Unlock: The Abstraction — The Process

### os-02
Q: Name the four conditions for deadlock, and the cheapest one to break in real code.
A: Mutual exclusion, hold-and-wait, no preemption, circular wait. Usually circular wait: always take locks in one global order.
Unlock: four conditions for deadlock

### os-03
Q: Why is fork() of a 10 GB process almost instant?
A: Copy-on-write. Only the page tables are copied, and both processes share the physical pages as read-only. A page is copied when one of them first writes to it.
Unlock: **Demand paging, copy-on-write

### net-01
Q: Why does TCP need three handshake messages and not two?
A: Each side must send its starting sequence number and have it acknowledged. SYN, SYN-ACK, ACK is the minimum. With two, the server never learns that its number arrived, and an old duplicate SYN could open a phantom connection.
Unlock: **Three-way handshake**

### net-02
Q: Thousands of sockets are in TIME_WAIT. Which side holds them, why do they exist, and what is the usual fix?
A: The side that closed first. The state lets the last ACK be resent and stops late packets from reaching a new connection on the same ports. Usual fix: reuse connections (keep-alive, pooling).
Unlock: **Four-way teardown**

### net-03
Q: Flow control vs congestion control: who does each one protect?
A: Flow control protects the receiver, through the window it advertises. Congestion control protects the network, through a window the sender estimates from loss or delay. The sender obeys the smaller of the two.
Unlock: **Congestion control**: slow start
