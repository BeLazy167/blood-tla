---- MODULE T ----
\* The condition of the property comes out of a function that only the evaluator can make, so it is a stored value. It never holds.
EXTENDS Naturals, TLC
VARIABLE x
Init == x = 0
Next == x < 5 /\ x' = x + 1
Table(n) == (n :> (n > 20)) @@ (9 :> TRUE)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Ends == <>(Table(x)[x])
====
