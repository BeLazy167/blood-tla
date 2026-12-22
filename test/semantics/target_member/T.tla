---- MODULE T ----
EXTENDS Integers
VARIABLE x
P == x'
Init == x = 0
Next == P \in {1, 2}
Inv == x = 0
====
