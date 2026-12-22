---- MODULE passed ----
\* Operators that are passed as arguments and then assign.
EXTENDS Naturals
VARIABLES eq, in, sub, act, implied
Do(O(_, _), a, b) == O(a, b)
Run(P(_)) == ([i \in {3} |-> P(i)])[3]
Init == eq = 0 /\ in = 0 /\ sub = {} /\ act = 0 /\ implied = 0
Next == /\ Do(=, eq', 1 - eq)
        /\ Do(\in, in', 1..2)
        /\ Do(\subseteq, sub', {"a", "b"})
        /\ Run(LAMBDA a : act' = a)
        /\ Do(=>, TRUE, implied' = 1)
====
