---- MODULE T ----
EXTENDS Integers
EXTENDS Sequences
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == x = Len(<<>>)
====
