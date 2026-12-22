
## Introduction 

As single computer peformance reached a limit, we had a necessity to make other computers coordinate and complete the work 
but that we as a developer need to coordinate and make use of the multicore , and our software should handle all that, 

Spark is a abstraction and lets us write code that can scale to one to million cpus , 


That sentence is the engine of Spark's parallelism, so let's make it tangible:

A partition is a chunk of your data (much more on this in Module 03).
A task is the work of applying your computation to one partition.
A core is a worker that can run one task at a time.

### One Usecase of opening a 20GB file

Imagine opening a 20 GB file and notepad makes the encoding size larger, adds a edit control buffer and which causes paging and leads to slowness



### Analogy 
one chef vs. a coordinated kitchen. Imagine you must chop 10,000 onions. One chef (a single machine) working alone will take all night. The obvious fix is to hire 100 chefs (a cluster). But 100 chefs in a kitchen is chaos unless someone hands out cutting boards, assigns each chef a crate of onions, and collects the results into one bowl. Spark is that head chef — the coordinator who turns a mob of workers into a smoothly parallel operation. You just say "chop these onions"; Spark figures out who does what.

## Execution Modes
Cluster Mode : -> 
Client Mode : -> Driver stays on the machine,  executors run on cluster's worker nodes 
Local mode : ->  Entire app (driver and executors run on single machine), 


### Distributed 

Spark has three ways to handle the distributed computing , 
1. RDDs
2. DataFrames
3. Datasets



2. Dataframes are like relational tables but , except its rows are partioned
 A DataFrame query written in Python, Scala, Java, or R all get compiled to the identical, highly optimized execution plan.
 DataFrames give you full Catalyst optimization with a clean API. 