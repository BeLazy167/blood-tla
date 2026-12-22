---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES f, x
Init == (x = 0 \/ x = 1) /\ f \in [1..4 -> 0..3] /\ (x = 0 => f[1] = f[2])
Next == UNCHANGED <<f, x>>
Inv == ~(x = 1 /\ f = <<3, 2, 1, 0>>)
====
