---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x \in {0, 1}
Next == x' = x
vars == x
Spec == Init /\ [][Next]_vars
P1 == x # 1
P2 == (1 \div x = 1) => <>(x = 1)
====
