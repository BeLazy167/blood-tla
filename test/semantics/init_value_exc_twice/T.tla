---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
T1 == <<1, 2>>
Init == x \in {0, 1, 2}
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == [[<<1, 2>> EXCEPT ![9] = 1] EXCEPT ![9] = 1][x + 7] = 1
====
