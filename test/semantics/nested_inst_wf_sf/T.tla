---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Abs WITH x <- (IF x = 1 THEN 1 ELSE x % 2)
Init == x = 0
Next == x' = (x + 1) % 2
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == I!P
====
