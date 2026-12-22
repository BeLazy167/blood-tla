---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y, z
Op == (1 :> (x + 2 * y + 10 * x' + 100 * y'))
Init == x = 0 /\ y = 0 /\ z = (1 :> 0)
Next ==
  \/ (x' = x /\ y' = (y + 1) % 3 /\ z' = Op)
  \/ (y' = y /\ x' = (x + 1) % 3 /\ z' = Op)
Inv == (x = 1 /\ y = 0) => z[1] # 100
====
