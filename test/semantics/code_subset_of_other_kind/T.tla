---- MODULE T ----
EXTENDS Integers
VARIABLES c, S, x
Init == c = "a" /\ S = {"a"} /\ x = 0
Next == \/ x' = 1 - x /\ UNCHANGED <<c, S>>
        \/ x = 1 /\ S \subseteq {1, 2} /\ x' = x /\ UNCHANGED <<c, S>>
====
