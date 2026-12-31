---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4 /\ PrintT((0 - x) \div 3)
Inv == (0 - x) \div 5 \in {0, 0 - 1}
====
