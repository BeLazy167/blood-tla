---- MODULE T ----
EXTENDS Integers
VARIABLE f, s
RECURSIVE Sum(_, _)
Sum(g, S) == IF S = {} THEN 0 ELSE LET p == CHOOSE q \in S : TRUE IN g[p] + Sum(g, S \ {p})
Init == f \in [1..2 -> 0..1] /\ s = 0
Next == s' = Sum(f, 1..2) /\ UNCHANGED f
====
