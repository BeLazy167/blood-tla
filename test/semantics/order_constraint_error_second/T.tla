---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..3
\* C fails on 6, after 5 was stored and before 7 breaks Inv
Next == x < 5 /\ (x' = x \/ (x = 2 /\ x' \in 5..7))
C == x = 6 => 1 \div 0 = 1
Inv == x # 7
====
