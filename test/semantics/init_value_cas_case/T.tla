---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Id(p) == p
Init == x \in (CASE 1 = 5 -> {} [] OTHER -> {<<0>>, <<1>>})
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
