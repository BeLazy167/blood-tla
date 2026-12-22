---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Shown == Next /\ PrintT(x)
Spec == Init /\ [][Next]_x /\ WF_x(Shown)
P == <>(x = 3)
====
