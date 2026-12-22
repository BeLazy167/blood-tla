---- MODULE Abs ----
VARIABLES a, b
Init == a = 0 /\ b = 0
Next == a' = 0 /\ b' = 1
Spec == Init /\ [][Next]_<<a, b>> /\ WF_<<a, b>>(Next)
====
