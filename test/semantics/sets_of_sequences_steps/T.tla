---- MODULE T ----
\* A step for each sequence of a set, in TLC's order: shorter ones first, then by their elements.
EXTENDS Integers, FiniteSets, Sequences
VARIABLES S, x
Init == S = {<<2, 1>>, <<3>>, <<1, 2>>, <<>>} /\ x = 0
Next == x < 3 /\ \E s \in S \cup {<<x>>, <<x, 0>>} : x' = x + 1 /\ S' = (S \ {s}) \cup {Append(s, x)}
Inv == <<2, 1, 0>> \notin S
====
