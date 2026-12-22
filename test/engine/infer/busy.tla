---- MODULE busy ----
\* From the second round on, one case of Next can be looked at for ever. Only what that case changes is given up. An
\* invariant over many combinations says nothing instead.
EXTENDS Naturals
VARIABLES settled, follows, busy
RECURSIVE Choice(_)
Choice(n) == (busy = 2 /\ busy' = 1) \/ Choice(n + 1) \/ Choice(n + 1)
Init == settled = 0 /\ follows = 0 /\ busy = 0
Next == \/ settled' = 1 - settled /\ follows' = settled /\ UNCHANGED busy
        \/ (IF busy = 0 THEN busy' = 1 ELSE ((\E y \in {busy} : y > 5) /\ Choice(0))) /\ UNCHANGED <<settled, follows>>
Many == \A a \in 1..30 : \A b \in 1..30 : \A c \in 1..30, d \in 1..30 : settled + a + b + c + d > 0
====
