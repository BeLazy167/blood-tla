---- MODULE T ----
EXTENDS Naturals, TLC, Sequences
CONSTANT N
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y = "a"
Up(k) == x < N /\ x' = x + k /\ UNCHANGED y
Flip == x = 2 /\ y' = "b\"q" /\ x' = x
Next == \E k \in {1, 2} : Up(k) \/ Flip
Spec == Init /\ [][Next]_vars
Fair == Spec /\ WF_vars(Next)
Small == x < 3
Live == <>(y = "z")
Step == [][x' >= x + 1]_x
First == x = 1
Bad == x < 2 \/ x \in {"a"}
View == x
====
