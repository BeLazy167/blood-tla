---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 1
Next == \/ x = 1 /\ (x' = 10 \/ x' = 20 + Len(ToString(<<7>>)))
        \/ x # 1 /\ x' = x
Inv == /\ x # 10 \/ (ToString(<<8>>) # "nope")
       /\ x # 25 \/ PrintT(CHOOSE s \in {ToString(<<7>>), ToString(<<8>>)} : TRUE)
====
