---- MODULE T ----
EXTENDS Integers
VARIABLES t, x
Init == t = <<{0, 1}, 0>> /\ x = 0
Next == \/ x' = 1 - x /\ t' = <<0..1, 1>>
        \/ x' = 1 - x /\ t' = <<{0}, 0>>
Inv == t \in (SUBSET (0..1)) \X {0}
====
