---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Id(p) == p
Init == x \in (CASE 1 = 1 -> {SubSeq(<<1, 2>>, 1, 1), <<3>>} [] OTHER -> {<<0>>, <<1>>})
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
