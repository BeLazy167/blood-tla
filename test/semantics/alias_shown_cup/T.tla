---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1
Inv == x < 2
Al == [x |-> x, v |-> ({x} \cup SUBSET {1})]
====
