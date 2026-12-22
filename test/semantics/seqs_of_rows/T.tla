---- MODULE T ----
\* The elements are sets of numbers that are too far apart for a bit each.
EXTENDS Integers, FiniteSets, Sequences
VARIABLES q, x, y
Init == q = <<{0}>> /\ x = 0 /\ y = 0
Next ==
  /\ x' = (x + 43) % 301
  /\ \/ Len(q) < 2 /\ q' = Append(q, {x, 255 - (x % 200)}) /\ y' = Cardinality(q[1])
     \/ /\ Len(q) = 2
        /\ q' = IF q[1] = {x} \/ q[2] \ q[1] = {} THEN <<>> ELSE Tail(q)
        /\ y' = IF 0 \in Head(q) THEN 1 ELSE 2
     \/ /\ Len(q) = 1 /\ x > 250
        /\ q' = [q EXCEPT ![1] = {x - 251}]
        /\ y' = IF q = <<{3}>> \/ Head(q) \in {{7}, {8, 9}} THEN 3 ELSE 4
====
