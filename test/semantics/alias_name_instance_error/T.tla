---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Naturals
Init == x = 0
Next == x' = (x + 1) % 3
Inv == x < 1 \/ 1 \div 0 = 1
====
