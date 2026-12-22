---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE q
Init == q \in UNION {[1..2 -> {1, 2}], [1..1 -> 1..20]}
Next == q' = q
Inv == Len(q) # 2 /\ (Len(q) = 1 => 1 \div 0 = 0)
====
