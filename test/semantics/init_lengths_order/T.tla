---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Seqs == UNION {[1..n -> 0..2] : n \in {3, 1, 2}}
VARIABLES s
Init == s \in Seqs
Next == UNCHANGED s
Inv == s # <<1, 0>>
====
