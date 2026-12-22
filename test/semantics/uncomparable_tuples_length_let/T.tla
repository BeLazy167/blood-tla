---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = (LET s == {<<1>>, <<1, 2>>, <<1, "a">>} IN <<1>> \in s)
Next == UNCHANGED x
Inv == TRUE
====
