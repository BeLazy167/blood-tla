---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, s
Init == x \in 1..70 /\ s = CHOOSE c \in {"zz", "yy"} : TRUE
Next == UNCHANGED <<x, s>>
Spec == Init /\ [][Next]_<<x, s>>
P == [](x # 69 \/ s = "yy")
====
