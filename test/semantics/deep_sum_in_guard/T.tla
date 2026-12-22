---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE Sum(_)
Sum(S) == IF S = {} THEN 0 ELSE LET x == CHOOSE x \in S : TRUE IN x + Sum(S \ {x})
VARIABLES S
Init == S \in SUBSET (1..2)
Next == \E x \in 1..4 : x \notin S /\ Sum(S) < 7 /\ S' = S \cup {x}
Inv == Sum(S) # 10
====
