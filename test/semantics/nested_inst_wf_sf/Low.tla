---- MODULE Low ----
EXTENDS Integers
VARIABLE c
Step == (c = 1 /\ c' = 0) \/ (c = 0 /\ c' = 1) \/ UNCHANGED c
FairW == WF_c(Step)
FairS == SF_c(Step)
====
