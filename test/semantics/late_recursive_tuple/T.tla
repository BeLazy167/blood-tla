---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F[i \in 0..2] == IF i = 0 THEN 0 ELSE IF i = 2 THEN 1 \div 0 ELSE F[i - 1]
Init == x = 0
Next == UNCHANGED x
Inv == Len(<<F>>) = 1
====
