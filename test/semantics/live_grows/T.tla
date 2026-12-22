---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = IF x < 300 THEN x + 7 ELSE x - 300
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == []<>(x > 299)
Q == []<>(x = 5)
====
