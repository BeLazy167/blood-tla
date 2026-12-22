---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == {<<a, b>> \in {<<1, 2>>, <<1, 2, 3>>} : TRUE} = {<<1, 2>>}
====
