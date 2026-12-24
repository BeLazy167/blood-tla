---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(a) == INSTANCE M WITH v <- Print(<<"v", a, x>>, x + a), w <- Print(<<"w", a, x>>, x + a)
G(a) == INSTANCE M WITH v <- x, w <- Print(<<"gw", a, x>>, x + a)
Outer == INSTANCE Mid WITH y <- 0
Init == x = 0
Next == x = 0 /\ x' = 1
Inv == F(1)!Inner /\ (x = 0 => ENABLED G(1)!Step) /\ Outer!Check
====
