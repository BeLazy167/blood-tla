---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES a, b
Init == a = {} /\ b = {}
New(x) == [t |-> "p", b |-> x, v |-> <<x, 0>>]
Next == \/ \E x \in 0..2 : a' = a \cup {New(x)} /\ b' = b
        \/ \E x \in 0..2 : b' = b \cup {New(x)} /\ a' = a
        \/ a \subseteq b /\ a # {} /\ b' = b \ a /\ a' = a \cap {New(1)}
Inv == New(2) \in a => ~(a \subseteq b)
====
