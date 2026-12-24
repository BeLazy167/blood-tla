---- MODULE T ----
EXTENDS Integers
VARIABLE x, y
Init == x = 1 /\ y = 2
Next ==
    \/ x = 1 /\ x' = 2 /\ UNCHANGED <<y, x>>
    \/ x = 1 /\ x' = 2 /\ y' = 3
    \/ x = 2 /\ x' = 1 /\ UNCHANGED <<y, y>>
ActProp == [][x = 1 => ~UNCHANGED <<x, y>>]_<<x, y>>
Spec == Init /\ [][Next]_<<x, y>>
====
