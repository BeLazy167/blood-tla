---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == SubSeq(\"abc\", 2, 2) = \"b\"
====
