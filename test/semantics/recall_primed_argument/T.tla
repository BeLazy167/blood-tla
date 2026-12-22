---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y, z
Later(v) == (1 :> v') @@ (2 :> v)
Init == x = 0 /\ y = 5 /\ z = (1 :> 0)
Next == x' = (x + 1) % 3 /\ y' = 9 - y /\ (z' = Later(x) \/ z' = Later(y) \/ z' = Later(x + y))
Inv == z[1] # 7
====
