---- MODULE T ----
\* Unique-witness CHOOSE must not evaluate a failing predicate ahead of TLC's order.
EXTENDS Integers, FiniteSets
VARIABLES W, x
Init == W = {100, 200, 300} /\ x = 0
Next ==
    /\ x < 2
    /\ x' = x + 1
    /\ LET a == CHOOSE p \in W : 100 \div p = 1 /\ \A q \in W : 100 \div q = 1 => q = p
       IN W' = (W \ {a}) \cup {IF x = 0 THEN 0 ELSE 100}
====
