---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
LEMMA x = 0 OBVIOUS
   Yy == 3
Inv == Yy \in {1, 2, 3}
====
