---- MODULE T ----
EXTENDS Integers
VARIABLE x
A == 42
LOCAL H == 7
---- MODULE Inner ----
EXTENDS Sequences
B == Len(<<A>>)
====
I == INSTANCE Inner

Init == x = 0
Next == UNCHANGED x
Inv == I!B = 1
====
