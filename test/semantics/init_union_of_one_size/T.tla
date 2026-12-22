---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES s
Init == s \in UNION {[1..1 -> {1, 2}], [1..1 -> {2, 3}], [1..2 -> {1, 2}]}
Next == UNCHANGED s
Inv == Len(s) < 3
====
