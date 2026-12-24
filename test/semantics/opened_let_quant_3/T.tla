---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x
I(p, q, r) == INSTANCE M WITH c <- p * 3 + q * r
Init == x = 0
Next == \E p \in 0..2 : x' = (x + I(p, 1, 2)!Op(x)) % 7
====
