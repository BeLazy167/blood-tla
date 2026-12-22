---- MODULE T ----
EXTENDS Integers
VARIABLE x
A == 42
LOCAL H == 7
---- MODULE Inner ----
CONSTANT A
B == A
====
I == INSTANCE Inner

Init == x = 0
Next == UNCHANGED x
Inv == I!B = 42
====
