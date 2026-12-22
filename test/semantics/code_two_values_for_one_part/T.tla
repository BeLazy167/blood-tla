---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = <<0, 0>>
Next == \/ x < 3 /\ x' = x + 1 /\ y' = y /\ f' = [f EXCEPT ![1] = x + 1]
        \/ x = 1 /\ y = 0 /\ x = 2 /\ y' = 1 /\ UNCHANGED <<x, f>>
        \/ f[1] = 2 /\ f[2] = 0 /\ f[1] = 1 /\ y' = 2 /\ UNCHANGED <<x, f>>
====
