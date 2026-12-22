---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES s
Init == s \in UNION {[1..1 -> {1, 2}], [1..2 -> {"a", "b"}]}
Next == UNCHANGED s
Inv == s # <<2>>
====
