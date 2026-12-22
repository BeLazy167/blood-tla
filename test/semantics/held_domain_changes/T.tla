---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, f
Init == x = 0 /\ f = (0 :> "a")
Next == \/ x < 3 /\ x' = x + 1 /\ f' = f @@ (x + 1 :> "b")
        \/ x < 3 /\ f[x] = "a" /\ x' = x + 1 /\ f' = [f EXCEPT ![x] = "c", ![7] = "d"]
        \/ x = 3 /\ f[2] = "b" /\ x' = 4 /\ f' = f
====
