---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Ze == \"z\"
Inv == (CHOOSE s \in {\"a\", \"z\"} : TRUE) = \"z\"
====
