---- MODULE Low ----
EXTENDS Integers
VARIABLE c
Init == c = 0
Next == c' = 1 - c
Spec == Init /\ [][Next]_c /\ WF_c(Next)
====
