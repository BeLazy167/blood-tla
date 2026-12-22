---- MODULE T ----
\* A member of W that does not pass is not in the filter, whether it is known or worked out.
EXTENDS Integers, FiniteSets
VARIABLES W, x
Init == W = {7, 300} /\ x = 0
Next ==
  \/ 6 \in {i \in W : i > 7} /\ W' = {} /\ x' = 1
  \/ x + 299 \in {i \in W : i % 2 = 0} /\ W' = {} /\ x' = 2
  \/ 107 \notin {i \in W : i % 2 = 0} /\ x' = 3 /\ W' = W
  \/ Cardinality(W) = 2 /\ W' = {(i + 100) % 401 : i \in W} /\ x' = 0
====
