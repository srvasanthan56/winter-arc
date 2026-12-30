## Introduction

Data structures are a way to store data in a efficient manner in Memory namely Random Access Memory (RAM)

## Python Built-in Collection data types

*List* is an ordered collection of references to data objects, 
Lists are mutable; strings are immutable

- Lists are written as comma-delimited values enclosed in square brackets.

```
# Concatenation
def test1():
    l = []
    for i in range(1000):
        l = l + [i]

# Append
def test2():
    l = []
    for i in range(1000):
        l.append(i)

def test3():
    l = [i for i in range(1000)]

def test4():
    l = list(range(1000))   
```

`timeit.timeit(test1,number=1000)`
pop(ø) is O(n) while

pop()

is O(1). because when we remove the first element all the elments should be shifted 
When you remove the first element of a list, all the other elements of the list must be shifted forward.

*Tuples* are very similar to lists in that they are heterogeneous sequences of data. The difference is that a tuple is immutable, like a string. A tuple cannot be changed.

- Tuples are written as comma-delimited values enclosed in parentheses

List and Tuples belong to sequences, so they support basic indexing, splicing, 


*Set* is an unordered collection of zero or more mutable python data objects

- Set is written as comma-delimited values enclosed in curly braces

 *Dictionaries* are collections of associated pairs of items where each pair consists of a key and a value.

-  Dictionaries are written as comma-delimited key:value pairs enclosed in curly braces. For example,

he thing that is most important to notice right now is that the get item and set item operations on a dictionary are $O(1)$


*String IS IMMUTABLE*

## Mutability and Immutability

>>> c = 1
>>> id(c)
140721092121720
>>> c = 10
>>> id(c)
140721092122008
>>>

We can see that , for every assignment of value, c gets a new address , for a list

>>> li = [1,2,3]
>>> id(li)
2245814460992
>>> li[1] = 10
>>> id(li)
2245814460992
>>> li.append([1,2,3])
>>> li
[1, 10, 3, [1, 2, 3]]

>>> id(li)
2245814460992
>>> id(li[1])
140721092122008
>>> li[1] = 40000
>>> id(li[1])
2245814191248


## Complexity 

Big O

```
a=5
b=6
c=10
for i in range(n):
   for j in range(n):
      x = i * i
      y = j * j
      z = i * j
for k in range(n):
   w = a*k + 45
   v = b*b
d = 33
```
$T(n) = 3 + 3n^2 + 2n + 1 = 3n^2 + 2n + 4$

Therefore it could be dominant as $
O(n^2)$

*Time complexity is a function that takes the input size n and returns the number of steps, T(n). Big O, Ω and Θ describe how that function grows.*

Each of the three terms describes the curve of the step count T(n) , 
O (Big Oh) is a ceiling. The curve never goes above it.
Ω (Big Omega) is a floor. The curve never goes below it.
Θ (Big Theta) means both fences hug the curve, so the growth rate is exactly that.

### Big O - Ceiling 

Upper Bound

Grows no faster than this , 
We can tell that this algorithm will not exceed this time 


### Big Omega - Floor

Lower bound

It takes at least this much , growing no slower
We can tell that this algorithm will not go below this time 


### Big Theta - Exact
 Tight Bound

Its both O and Omega 


### Thinking in terms of Functions

So always pick a scenario (best, worst, average) and count the steps. The ordinary function of n.
Best case : T(n) = 1
Worst case : T(n) = log N 

2. Describe how that func grows 

![](/assets/bigOhComplexity.png)

What Θ is for

Θ says the growth is exactly this: the ceiling and floor match. Use it when you want to be precise or when the algorithm has no gap:

Merge sort is Θ(n log n) in every case, so you can say that directly.
Iterating over an array once is Θ(n).

#### Summary
Identifying whether worst, best, average case tells us T(n)
Then which bound we put on that function , O (upper), Ω (lower) or Θ (both, tight).

Why Big-O is common?
For a Linear search , the best case is Θ(1), but O(1), O(n) or O(n²), since all are upper bounds and is correct
and it tells you
It won't grow faster than this

"O(n)" is expected to mean the tightest upper bound you can give. Answering O(n²) for linear search is technically true but not useful.


### Stacks

Stacks are list, which inherits LIFO property and also has a special feature called *reversal* , where we start to insert the records and then we can remove all the items it will be exactly look like the reverse order of the items in which we enter

Implementation of stack
```
class Stack:
     def __init__(self):
         self.items = []

     def isEmpty(self):
         return self.items == []

     def push(self, item):
         self.items.append(item)

     def pop(self):
         return self.items.pop()

     def peek(self):
         return self.items[len(self.items)-1]

     def size(self):
         return len(self.items)
```

Census UK Total Records - 117917681
Census UK DPO Records - 190885
Census UK EANS - 799196
Census UK DPO EANS - 32289