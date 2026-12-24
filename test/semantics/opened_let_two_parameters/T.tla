---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x
I(p, q) == INSTANCE M WITH c <- p * 3 + q
Init == x = 0
Next == \E p \in 0..2 : x' = (x + I(p, 1)!Op(x)) % 7
====
