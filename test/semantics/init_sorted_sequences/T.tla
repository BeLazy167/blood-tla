---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Seqs == UNION {[1..n -> 1..3] : n \in 0..4}
Sorted == {s \in Seqs : \A i, j \in 1..Len(s) : i < j => s[i] <= s[j]}
VARIABLES s, n
Init == s \in Sorted /\ n = Len(s)
Next == n > 0 /\ n' = n - 1 /\ UNCHANGED s
Inv == s \in Sorted /\ (n = 1 => s # <<3>>)
====
