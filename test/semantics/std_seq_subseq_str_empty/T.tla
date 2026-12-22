---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == SubSeq("abcd", 3, 2) = ""
====
