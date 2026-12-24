---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x
J == INSTANCE M WITH c <- Print("c", x + 1)
Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ J!Self(2) > 0
====
