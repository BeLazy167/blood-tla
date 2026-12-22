---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == 0 \in {IF j = 0 THEN 0 ELSE 1 \div 0 : j \in 0..1}
====
