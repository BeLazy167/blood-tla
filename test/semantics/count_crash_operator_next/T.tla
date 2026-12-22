---- MODULE T ----
EXTENDS Naturals, TLC, Aa
VARIABLE x
R == 7
R2 == 6
Mine(a) == a
I(z) == INSTANCE Aa
Init == x \in 0..2
Next == x' = x /\ I(1)!Op(2) = 7
Inv == x < 9
====
