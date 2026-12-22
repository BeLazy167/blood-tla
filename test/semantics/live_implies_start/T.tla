---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in {0, 5}
Next == x' = IF x < 5 THEN (x + 1) % 4 ELSE 5 + ((x - 4) % 3)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == x = 5 => <>(x = 7)
Q == x = 5 => []<>(x = 3)
====
