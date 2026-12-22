---- MODULE T ----
EXTENDS Integers
VARIABLES a, b
Init == a = <<2>> /\ b = <<>>
Next == b' = a /\ a' = 7
Same == a = b
I == a = b \/ 1 = 1
Spec == Init /\ [][Next]_<<a, b>>
P == <>(a # b /\ a = <<3>>)
====
