---- MODULE T ----
\* A function that uses itself, on a set with few values.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Sum(T) == LET f[U \in SUBSET T] == IF U = {} THEN 0 ELSE LET u == CHOOSE u \in U : TRUE IN u + f[U \ {u}] IN f[T]
Next == x < 9 /\ S' \in {S \cup {x % 4}, S} /\ x' = Sum(S) + x + 1
====
