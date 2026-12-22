---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == Init /\ [](LET s == [Next]_x IN s)
Inv == x = 0
====
