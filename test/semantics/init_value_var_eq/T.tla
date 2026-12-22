---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = <<0>>
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
