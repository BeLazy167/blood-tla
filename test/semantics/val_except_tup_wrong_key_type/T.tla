---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == [<<1, 2>> EXCEPT !["a"] = 3] = <<1, 2>>
====
