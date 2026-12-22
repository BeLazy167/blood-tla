---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1, 2}
Next == x' = x
Inv == {{m \in Nat : m > i} : i \in {0, 1}} = {1}
====
