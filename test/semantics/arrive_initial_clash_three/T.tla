---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = {1, <<1>>, "a", 2}
Next == UNCHANGED x
Inv == TRUE
====
