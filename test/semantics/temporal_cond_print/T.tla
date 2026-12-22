---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == IF PrintT("seen") \/ x = 0 THEN []<>(x = 2) ELSE []<>(x = 7)
====
