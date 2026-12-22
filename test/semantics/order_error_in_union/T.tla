---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q \in UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]} /\ n = 0
Next == n' = 0 /\ q' = q
Inv == Len(q) # 2 /\ (Len(q) = 1 => 1 \div 0 = 0)
====
