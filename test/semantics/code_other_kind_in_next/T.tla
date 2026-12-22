---- MODULE T ----
EXTENDS Integers
VARIABLES f, y
Init == f = {} /\ y = 0
A == f' = 1 /\ y < 0 /\ y' = 0
B == y' = 1 /\ UNCHANGED f
all == <<f, y>>
Next == A \/ B
Spec == Init /\ [][Next]_all /\ WF_all(Next)
P0 == []<><<B>>_all
====
