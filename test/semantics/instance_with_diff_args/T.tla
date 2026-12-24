---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(a) == INSTANCE M WITH w <- Print(<<"arg", a>>, a * 10)
Init == LET L(a) == INSTANCE M WITH w <- Print(<<"let", a>>, a + 1)
        IN x = F(1)!Use + F(2)!Use + F(1)!Use + F(3)!R(3) + L(1)!Use + L(2)!Use
Next == x' = x
====
