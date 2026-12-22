---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES S, k
Init == S = {<<[a |-> 1], 2>>, <<[a |-> 3, b |-> 1], 4>>} /\ k = 0
Next == \E <<r, y>> \in S : k' = r.a + y /\ S' = S \ {<<r, y>>}
Inv == k < 8
====
