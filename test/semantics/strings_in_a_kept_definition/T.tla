---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
\* Not constant by its level, but its value reads no variable, so it is kept once no new string is met
D == IF TRUE THEN ToString(<<7>>) ELSE ToString(x)
Init == x \in 1..2
\* 2 meets <<7>> twice in a step that also prints; the invariant on 10 meets <<8>> before it
Next == \/ x = 1 /\ x' = 10
        \/ x = 2 /\ x' = 20 + Len(D) + Len(D)
Inv == /\ x # 10 \/ PrintT(ToString(<<8>>))
       /\ x # 30 \/ PrintT(CHOOSE s \in {ToString(<<8>>), D} : TRUE)
====
