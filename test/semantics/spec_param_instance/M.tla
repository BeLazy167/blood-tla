---- MODULE M ----
CONSTANT k
VARIABLE a
Init == a = k
Next == a' = a
Spec == Init /\ [][Next]_a
====
