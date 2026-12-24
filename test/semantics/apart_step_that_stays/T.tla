---- MODULE T ----
\* The condition about a step divides by the difference of its two states. No step of Next stays, so only the step that TLC adds for
\* each state itself fails.
EXTENDS Integers
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y = 0
Next == \E n \in 1..3 : x < 9 /\ x' = x + n /\ y' = n
Good == x > 3 => 6 \div (x' - x) > 0
Spec == Init /\ [][Next]_vars
Ends == <>[][Good]_y
====
