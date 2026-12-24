---- MODULE T ----
\* The same without the step that stays: its condition holds before the division.
EXTENDS Integers
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y = 0
Next == \E n \in 1..3 : x < 9 /\ x' = x + n /\ y' = n
Good == x' = x \/ 6 \div (x' - x) > 0
Spec == Init /\ [][Next]_vars
Ends == <>[][Good]_y /\ <>[][Good /\ x' >= x]_vars
====
