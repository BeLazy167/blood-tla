---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == x' = x
Spec == Init /\ [][Next]_x
V == [i \in {<<"aaaaaa", j>> : j \in 1..5} |-> i]
Inv == x = 1
Prop == <>((Cardinality(<<V>>)) = x)
====
