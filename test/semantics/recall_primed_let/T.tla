---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, z
Init == x = 0 /\ z = (1 :> 0)
Next == x' = (x + 1) % 4 /\ LET d == x + 1 IN z' = (1 :> d') @@ (2 :> d)
Inv == z[1] # 4
====
