---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
CT == <<1, 2>>
CT2 == {1, 2}
Op(a) == <<a>>
Init == x = 1 /\ y = <<x>>
Next == UNCHANGED <<x, y>> /\ {{1}} = {s \in SUBSET {x} : 1 \div 0 = 1}
Inv == TRUE
====
