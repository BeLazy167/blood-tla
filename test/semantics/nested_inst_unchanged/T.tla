---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == (x = 0) \/ (x = 1)
I == INSTANCE Abs WITH x <- (IF x = 1 THEN 1 ELSE x % 3)
A == (x = 1 /\ x' = 0)
B == (x = 1 /\ x' = 0) \/ (x = 1 /\ UNCHANGED x)
Joint == A /\ I!N
Next == A \/ B
Spec == Init /\ [][Next]_x
Prop == I!F0
====
