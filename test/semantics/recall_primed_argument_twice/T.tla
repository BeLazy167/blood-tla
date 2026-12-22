---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, z
Low(v) == (1 :> v') @@ (2 :> v)
High(w) == Low(w * 2)
Init == x = 0 /\ z = (1 :> 0)
Next == x' = (x + 1) % 3 /\ z' = High(x + 1)
Inv == z[1] # 6
====
