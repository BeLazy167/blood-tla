---- MODULE T ----
\* The same with a name for each part of the member.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {<<0, 0>>, <<3, 5>>, <<7, 7>>} /\ x = 0
Pairs == (0..7) \X (0..7)
Next == x < 3 /\ \E <<a, b>> \in S : x' = x + 1 /\ S' = {q \in Pairs : (q[1] * (a + x) + q[2] * b + x) % 11 = 3 /\ q[1] + b < 9} \cup {<<b, a>>}
====
