---- MODULE T ----
\* The invariant fits into generated code. Looking for each entry in the code whether it still holds used up the room of the step, and the
\* evaluator did every state.
EXTENDS Integers, Sequences
VARIABLES x, q, w
vars == <<x, q, w>>
Wide(k) == [i \in 1..40 |-> ((k + 3) * 99991 * i) % 1000003]
Init == x = 0 /\ q = <<1>> /\ w = Wide(0)
Step(n) == x < 9 /\ x' = x + n /\ q' = <<n>> /\ w' = Wide(x + n)
Next == Step(1) \/ Step(2) \/ (x > 3 /\ Step(3)) \/ (x > 4 /\ Step(4)) \/ (x > 5 /\ Step(5)) \/ (x > 9 /\ x' = 0 /\ UNCHANGED <<q, w>>)
Spec == Init /\ [][Next]_vars
Can == x > 8 \/ ENABLED (x' = x + Head(q) /\ \E n \in 1..9000 : w[1 + (n % 40)] + n > w[1 + ((n + 1) % 40)] + x' /\ q' = <<n>> /\ w' = w)
====
