---- MODULE T ----
\* One of the two records lacks the field that k names.
EXTENDS Integers, FiniteSets
VARIABLES r, k, y
Init == r = [a |-> 1, b |-> 2] /\ k = "a" /\ y = 0
Next == y < 9 /\ y' = r[k] + y /\ r' \in {[a |-> 1, b |-> 2], [a |-> 3]} /\ k' \in {"a", IF y > 2 THEN "b" ELSE "a"}
====
