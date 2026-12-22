---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == ToString([a |-> 0, z |-> 1]) = \"[a |-> 0, z |-> 1]\"
====
