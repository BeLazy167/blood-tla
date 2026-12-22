---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
CT == <<1, 2>>
CT2 == {1, 2}
Op(a) == <<a>>
Init == x \in {1, 2, 3} /\ y = <<x>>
Next == UNCHANGED <<x, y>>
Inv == [i \in {3} |-> <<x>>][3][7] = 1
====
