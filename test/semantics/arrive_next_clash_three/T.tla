---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = {1, <<1>>, "a", 2}
Inv == TRUE
====
