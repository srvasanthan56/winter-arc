## Rough Idea

So Data Models is not a strict subject rather its a plethora of abstractions by various domains like 
from application devleoper we only interact with xml, json, data structures and api that change them 

and to store the data persistently we use database and have various way in which we can store data on disk, cache, and also how we can able to retreive them that matters thats a second 
and how the above gets arranged into byes and thats a different level of abstraction 
and at the bottom we have storage of bytes itself like using flash memory, magnetic , solid state (that is using transistors itself), optical etc 

so how we manage data so that it makes it feasible way to access and retrieve the data thats called it

### Structured 
data models are stacked layers, and each layer hides the mess below it.

| Layer | Who thinks here | Represented as |
|---|---|---|
| Application | app developer | objects, data structures, APIs |
| Storage model | database user | tables, documents, graphs |
| Database internals | database engineer | bytes in indexes and pages, in memory or on disk |
| Hardware | hardware engineer | electrical charge, magnetism, light |



Q: Facebook and Meta are one company with two names over time. How would you model that without losing either fact? Sketch the tables and columns?
