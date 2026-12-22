---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
RECURSIVE R(_)
R(n) == IF (n > 0 => x = 0) THEN <>(x = 1) ELSE R(n - 1)
Prop == R(0)
====
