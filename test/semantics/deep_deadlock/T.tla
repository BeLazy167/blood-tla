---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE Sum(_)
Sum(S) == IF S = {} THEN 0 ELSE LET x == CHOOSE x \in S : TRUE IN x + Sum(S \ {x})
VARIABLE S
Init == S = {}
Next == Sum(S) < 5 /\ \E x \in 1..3 : S' = S \cup {x}
====
