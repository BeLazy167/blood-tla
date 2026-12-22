---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == x < 5 /\ x' = x + 1 /\ UNCHANGED <<y, f>>
Exists == \E i \in 0..5 : i <= x /\ (i = 0 \/ f[i + 9] = 1)
All == ~(\A i \in 0..5 : i > x \/ (i # 0 /\ f[i + 9] = 1))
====
