---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
CT == <<1, 2>>
CT2 == {1, 2}
Op(a) == <<a>>
Init == x = 1 /\ y = <<x>>
Next == UNCHANGED <<x, y>> /\ Len(<<[i \in {1} |-> 1 \div 0]>>) = 1
Inv == TRUE
====
