---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = <<<<>>>>
Next == x' = [x EXCEPT ![1]["a"] = 1]
Inv == TRUE
====
