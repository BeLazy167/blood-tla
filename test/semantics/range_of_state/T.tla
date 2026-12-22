---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES a, b, S
Init == a = 0 /\ b = 0 /\ S = {}
Next == \/ b < 5 /\ b' = b + 1 /\ UNCHANGED <<a, S>>
        \/ a < b /\ a' = a + 1 /\ UNCHANGED <<b, S>>
        \/ \E x \in a..b : x \notin S /\ S' = {x} /\ UNCHANGED <<a, b>>
Inv == \A x \in S : x <= b
====
