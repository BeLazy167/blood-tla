---- MODULE settled ----
\* What the initial states give is all there is, so one round finds it and the next one sees that nothing changes.
EXTENDS Naturals
VARIABLES a, b, c
Init == a \in 0..2 /\ b \in {"x", "y"} /\ c \in SUBSET {1, 2}
Next == \/ a' = (a + 1) % 3 /\ UNCHANGED <<b, c>>
        \/ b' = (IF b = "x" THEN "y" ELSE "x") /\ UNCHANGED <<a, c>>
        \/ c' = {1, 2} \ c /\ UNCHANGED <<a, b>>
====
