---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, Bags
VARIABLES x, n
Odd(k) == k % 2 = 1
V == <<n, x % 3, Len(SelectSeq(IF n = 3 /\ x = 2 THEN <<>> ELSE <<x, n, 1>>, Odd))>>
Init == x = 0 /\ n = 0
Next == n < 5 /\ n' = n + 1 /\ x' \in 0..3
Inv == n < 6
====
