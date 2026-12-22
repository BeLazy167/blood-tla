---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == IF (FALSE => x = 0) THEN <>(x = 1) ELSE (1 \div 0 = 1)
====
