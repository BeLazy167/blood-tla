---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x \in {0, 1}
Next == x' = x
vars == x
Spec == Init /\ [][Next]_vars
Prop == x # 1 /\ ((1 \div x = 1) => <>(x = 1))
====
