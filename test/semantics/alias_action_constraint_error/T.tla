---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1
C == 1 \div (1 - x) = 1
Inv == TRUE
A == [y |-> x + 5]
====
