---- MODULE T ----
\* A number outgrows its 8 bits, so the engine starts again after a constant has printed.
EXTENDS Naturals, TLC
VARIABLES x, y
S == {s \in SUBSET {1} : PrintT(<<"listed", s>>)}
Init == x = 0 /\ y \in S
Next == x' = (IF \E n \in {x} : n > 300 THEN x ELSE x + 1) /\ y' = y
====
