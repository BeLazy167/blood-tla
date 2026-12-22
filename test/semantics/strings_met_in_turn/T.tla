---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 1..2
\* The invariant on the successor of 1 meets one string before the step from 2 meets the other
Next == \/ x = 1 /\ x' = 10
        \/ x = 2 /\ x' = 20 + Len(ToString(<<7>>))
Inv == /\ x # 10 \/ PrintT(ToString(<<8>>))
       /\ x # 25 \/ PrintT(CHOOSE s \in {ToString(<<7>>), ToString(<<8>>)} : TRUE)
====
