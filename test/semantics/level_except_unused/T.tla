---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == [<<1>> EXCEPT ![1] = LET y == x IN 2] = <<1>>
====
