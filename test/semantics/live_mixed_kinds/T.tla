---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == \/ x = 0 /\ x' = <<1>>
        \/ x = <<1>> /\ x' = <<>>
        \/ x = <<>> /\ x' = <<1>>
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == []<>(x = <<>>)
====
