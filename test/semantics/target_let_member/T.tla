---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == LET P == x' IN P \in {1, 2}
Inv == x = 0
====
