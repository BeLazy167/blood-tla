---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x
I(p) == INSTANCE M1 WITH c <- p + 1
Init == x = 0
Next == \E p \in 0..2 : x' = (x + I(p)!K(1)!Op(x)) % 7
====
