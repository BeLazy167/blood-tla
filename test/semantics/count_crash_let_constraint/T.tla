---- MODULE T ----
EXTENDS Naturals, TLC, Aa
VARIABLE x
R == 7
R2 == 6
Mine(a) == a
I(z) == INSTANCE Aa
Init == x \in 0..2
Next == x' = x
Inv == x < 9
C == x < 5 /\ LET K == INSTANCE Aa IN K!P = 7
====
