---- MODULE T ----
EXTENDS Integers, Bags, TLC
VARIABLES b, n
Init == b = [i \in {1, 2} |-> 1] /\ n = 0
Next == n < 4 /\ n' = n + 1 /\ b' = [b EXCEPT ![1] = @ - 1] /\ PrintT(<<n, BagIn(1, b), BagIn(3, b), BagIn(2, [i \in {2} |-> TRUE])>>)
Inv == BagIn(1, b) /\ ~BagIn(n + 3, b)
====
