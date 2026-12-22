---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
  THEOREM TRUE
    Yy == 3
Inv == Yy \in {1, 2, 3}
====
