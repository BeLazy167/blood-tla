---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x \in 0..3
\* What the step writes last comes after the checks of all its successors, and leads to none
Next == \/ x < 8 /\ x' \in {x + 4, x + 5}
        \/ x \in {1, 6} /\ PrintT(<<"after", x>>) /\ FALSE
Inv == x % 3 # 0 \/ PrintT(<<"seen", x>>)
====
