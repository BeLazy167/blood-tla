---- MODULE T ----
EXTENDS Integers
VARIABLE x
F(a) == a + 1
---- MODULE Inner ----
B == F(1)
====
I == INSTANCE Inner

Init == x = 0
Next == UNCHANGED x
Inv == I!B = 2
====
