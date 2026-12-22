---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == x' = x
Spec == Init /\ [][Next]_x
V == <<1, 2>>
Inv == x = 1
Prop == <>((Cardinality(<<V>>)) = x)
====
