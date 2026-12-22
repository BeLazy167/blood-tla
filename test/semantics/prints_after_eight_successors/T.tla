---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x \in 0..1
Next == \/ x \in 0..3 /\ x' \in (10 * x + 10)..(10 * x + 17)
        \/ x \in 0..3 /\ PrintT(<<"ninth of", x>>) /\ x' \in {x + 1, 90 + x}
Inv == x % 4 # 0 \/ PrintT(<<"seen", x>>)
====
