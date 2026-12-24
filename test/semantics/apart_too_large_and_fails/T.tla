---- MODULE T ----
\* The condition about a step is too large for a function and reads too much of the state for a table, and it fails for one step.
EXTENDS Integers, Sequences
VARIABLES x, q, w
vars == <<x, q, w>>
Wide(k) == [i \in 1..40 |-> ((k + 3) * 99991 * i) % 1000003]
Init == x = 0 /\ q = <<1>> /\ w = Wide(0)
Next == \E n \in 1..3 : x < 7 /\ x' = x + n /\ q' = (IF x = 4 /\ n = 2 THEN <<>> ELSE <<n>>) /\ w' = Wide(x + n)
Good == /\ x' > x
        /\ \E n \in 1..14000 : w[1 + (n % 40)] + n > w'[1 + ((n + 1) % 40)] /\ w'[1 + ((n + 7) % 40)] # n * x
        /\ Head(q') > 0
Spec == Init /\ [][Next]_vars
Ends == []<><<Good>>_vars
====
