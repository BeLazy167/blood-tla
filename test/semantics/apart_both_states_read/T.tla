---- MODULE T ----
\* The condition divides by something of the source and by something of the successor, and each is 0 for one step only.
EXTENDS Integers
VARIABLES x, y
vars == <<x, y>>
Init == x \in 1..4 /\ y = 1
Next == \E n \in 1..4 : x + y < 24 /\ x' = x + 1 /\ y' = (y * n + x) % 11
Good == x' # x /\ (x > 6 => 7 \div (y + x - 7) >= -20) /\ (x > 9 => 7 \div y' >= 0)
Spec == Init /\ [][Next]_vars
Ends == []<><<Good>>_vars
====
