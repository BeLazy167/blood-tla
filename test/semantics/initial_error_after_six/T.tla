---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == \/ x \in 0..5
        \/ PrintT("two more") /\ x \in 6..7
        \/ x = 1 \div 0
Next == UNCHANGED x
Inv == x # 1 \/ PrintT("one")
====
