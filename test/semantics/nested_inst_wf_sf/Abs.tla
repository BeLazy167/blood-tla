---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
L(p) == INSTANCE Low WITH c <- (IF x = p THEN 1 ELSE x % 2)
Joint == (x' = (x + 1) % 2) /\ L(0)!Step
P == L(0)!FairW /\ L(1)!FairS /\ WF_x(Joint) /\ SF_x(Joint)
====
