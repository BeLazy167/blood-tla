---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES msgs, n
Init == n = 0 /\ msgs = {[b |-> 1, v |-> <<7, 1>>], [c |-> 2, d |-> <<7, 2>>, e |-> 1]}
Next == n < 2 /\ n' = n + 1 /\ UNCHANGED msgs /\ \E m \in {x \in msgs : x.b = 1} : TRUE
====
