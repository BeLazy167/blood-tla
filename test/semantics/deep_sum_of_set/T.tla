---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE Sum(_)
Sum(S) == IF S = {} THEN 0 ELSE LET x == CHOOSE x \in S : TRUE IN x + Sum(S \ {x})
VARIABLES S, n
Init == S = {} /\ n = 0
Next == \E x \in 1..5 : S' = S \cup {x} /\ n' = Sum(S')
Inv == n = Sum(S) /\ n < 15
====
