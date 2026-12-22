---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == (CHOOSE <<i,j>> \in {[k \in 1..2 |-> k]} : i=1 /\ j=2) = <<1,2>>
====
