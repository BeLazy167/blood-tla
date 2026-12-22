---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = 0
vars == x
Spec == Init /\ [][Next]_vars /\ SF_<<x, 1 \div x>>(x = 5 /\ x' = 0)
Prop == <>(x = 1)
====
