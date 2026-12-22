---- MODULE T ----
EXTENDS Integers
VARIABLES a, b, n
Init == a = <<2>> /\ b = <<>> /\ n = 0
Next == b' = a /\ a' = 7 /\ n' = 1 - n
First == n = 0
Second == a = b \/ n < 9
I == a = b \/ n < 9
Spec == Init /\ [][Next]_<<a, b, n>>
====
