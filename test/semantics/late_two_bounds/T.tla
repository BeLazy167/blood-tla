---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == DOMAIN [i \in {1}, j \in {2} |-> 1 \div 0] = {<<1, 2>>}
====
