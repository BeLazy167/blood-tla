---- MODULE tables ----
\* Functions of two arguments, whose domain is a product that nobody lists.
EXTENDS Naturals
VARIABLES grid, marks, typed
I == 1..2
J == {"a", "b", "c"}
Init == grid = [i \in I, j \in J |-> 0] /\ marks = [p \in I \X J |-> "none"] /\ typed = [i \in I, j \in J |-> 0]
Next == \/ grid' = [i \in I, j \in J |-> IF grid[i, j] < 4 THEN grid[i, j] + 1 ELSE 0] /\ UNCHANGED <<marks, typed>>
        \/ \E i \in I, j \in J : marks' = [marks EXCEPT ![i, j] = IF i = 1 THEN "one" ELSE @] /\ typed' = [typed EXCEPT ![i, j] = i] /\ UNCHANGED grid
Types == typed \in [I \X J -> 0..2]
====
