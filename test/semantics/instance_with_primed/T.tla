---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(a) == INSTANCE M WITH v <- Print(<<"v", a, x>>, x)
Init == x = 0
Next == x < 2 /\ x' = x + 1 /\ F(1)!Check
====
