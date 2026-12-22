---- MODULE T ----
EXTENDS Integers
VARIABLES a, b
Init == a = 2147483640 /\ b = 2147483640
Move == \/ a = 2147483640 /\ a' = -2000000000 /\ b' = b
        \/ b = 2147483640 /\ b' = 7 /\ a' = a
        \/ a < -1999999998 /\ a' = a + 1 /\ b' = b
Next == Move \/ (b < 100 /\ a' = a /\ b' = b + 1 /\ a + b < 2147483647)
====
