---- MODULE T ----
\* An unused place in the row has the value of the first set in the list of its members, which is not empty here.
EXTENDS Integers, FiniteSets
VARIABLES G, x
S1 == 0..65
S2 == {66}
Init == G = {} /\ x = 0
Next ==
  /\ G' \in {{}, {S1}, {S2}, {S1, S2}}
  /\ x' = IF S2 \in G THEN 1 ELSE 0
====
