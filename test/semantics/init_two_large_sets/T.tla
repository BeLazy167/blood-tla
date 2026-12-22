---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x \in 1..90 /\ y \in {v \in 1..90 : v < 4} /\ x > y
Next == x' = y /\ y' = y
Spec == Init /\ [][Next]_<<x, y>>
P == [](x # 80 \/ y # 2)
====
