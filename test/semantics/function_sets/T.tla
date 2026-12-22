---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES f, g
Init == f \in [{1, 2} -> {"a", "b"}] /\ g \in [p : {1, 2}, q : BOOLEAN]
Next == \E h \in [{1, 2} -> {"a", "b"}] : f' = h /\ g' = [g EXCEPT !.q = h[1] = h[2]]
====
