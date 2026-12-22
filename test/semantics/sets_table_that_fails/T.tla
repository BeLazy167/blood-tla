---- MODULE T ----
\* The function that uses itself fails for one of the values that S can have.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Least(T) == LET f[U \in SUBSET T] == IF U = {} THEN 6 \div (4 - Cardinality(T)) ELSE f[U \ {CHOOSE u \in U : TRUE}] IN f[T]
Next == x < 5 /\ S' = S \cup {x} /\ x' = x + 1 /\ Least(S) > 0
====
