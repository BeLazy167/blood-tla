---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == (CHOOSE s \in {SubSeq("zy", 1, 1), SubSeq("ab", 1, 1)} : TRUE) \in {"z", "a"}
====
