---- MODULE Low ----
EXTENDS Integers
VARIABLE c
Step == (c = 1 /\ c' = 0) \/ (c = 0 /\ c' = 1) \/ UNCHANGED c
SqStep == [Step]_c
AngStep == <<Step>>_c
====
