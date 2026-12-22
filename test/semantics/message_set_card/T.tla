---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == x' = x
Spec == Init /\ [][Next]_x
V == {<<"aaaaaaaaaa", j>> : j \in 1..9}
Inv == x = 1
Prop == <>((Cardinality(<<V>>)) = x)
====
