---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES f, y
Init == f = <<1>> /\ y = 0
A == y = 2 /\ f' = {y} /\ y > 7 /\ y' = 0
B == y' = (y + 1) % 4 /\ f' = <<y>>
all == <<f, y>>
Next == A \/ B
Spec == Init /\ [][Next]_all /\ WF_all(Next)
P0 == []<>(y = 3)
====
