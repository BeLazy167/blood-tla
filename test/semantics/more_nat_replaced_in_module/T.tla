---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Small == 0..3
Init == x = 0
Next == UNCHANGED x
Inv == {n \in Nat : n > 1} = {2, 3}
====
