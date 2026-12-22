---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Check(a) == a = 0 /\ x' = 1 /\ (ENABLED (a = 1 /\ x' = 2))'
Init == x = 0
Next == Check(x)
Inv == x = 0
====
