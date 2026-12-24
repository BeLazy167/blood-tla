---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(a) == INSTANCE M WITH v <- x, u <- Print(<<"u", a, x>>, x + a), w <- Print(<<"in", a>>, a)
Init == F(1)!I
Next == x < 3 /\ F(1)!Act
====
