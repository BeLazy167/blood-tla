---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in 0..5
Next == x' = (x + 1) % 6
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(x > 1 /\ {x} = {"a"})
====
