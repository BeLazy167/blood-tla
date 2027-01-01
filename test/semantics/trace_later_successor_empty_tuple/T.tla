---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, f
Init == x = 0 /\ f = <<>>
Next == TRUE /\ ((x' = x + 1 /\ f' = f) \/ (x = 1 /\ x' = 9 /\ f' = [f EXCEPT !["a"] = 1]))
Inv == x < 2
====
