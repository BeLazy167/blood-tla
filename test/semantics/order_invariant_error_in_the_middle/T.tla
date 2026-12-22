---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..5
Next == x < 30 /\ x' \in {x + 6, x + 7}
\* Fails on a state that is neither the first nor the last of its level
Inv == x # 9 \/ 1 \div 0 = 1
====
