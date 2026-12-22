---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == x' = x
Spec == Init /\ [][Next]_x
V == <<[a |-> 1, b |-> {"one", "two"}], [a |-> 2, b |-> {"three", "four"}], [a |-> 3, b |-> {"five", "six"}]>>
Inv == x = 1
Prop == <>((Cardinality(<<V>>)) = x)
====
