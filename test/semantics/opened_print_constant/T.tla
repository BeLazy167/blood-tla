---- MODULE T ----
EXTENDS Integers, TLC
CONSTANT K
VARIABLES x
I == INSTANCE M WITH c <- Print("c", K + 1)
J(p) == INSTANCE M WITH c <- Print("d", K + p)
Init == x = 0
Next == x < 3 /\ x' = x + I!Op(1) - I!Op2 + J(2)!Op2 - J(1)!Op2
====
