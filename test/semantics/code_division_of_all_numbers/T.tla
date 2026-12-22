---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, a, b, c, d
Init == x \in {-2000000000, -7, -6, -1, 0, 1, 6, 7, 2147483647} /\ y = 0 /\ a = 0 /\ b = 0 /\ c = 0 /\ d = 0
Next == \/ y < 6 /\ x < 2147483640 /\ x' = x + 1 /\ y' = y + 1 /\ a' = 0 /\ b' = 0 /\ c' = 0 /\ d' = 0
        \/ a' = x \div 7 /\ b' = x % 7 /\ c' = x % 8 /\ d' = 7 /\ UNCHANGED <<x, y>>
        \/ a' = x \div 1000003 /\ b' = x % 1000003 /\ c' = x \div 1 /\ d' = 1000003 /\ UNCHANGED <<x, y>>
        \/ a' = x \div 3 /\ b' = x % 3 /\ c' = x % 1 /\ d' = 3 /\ UNCHANGED <<x, y>>
Exact == d = 0 \/ a * d + b = x
====
