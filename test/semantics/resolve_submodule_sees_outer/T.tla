---- MODULE T ----
A == 42
---- MODULE Inner ----
B == A
====
I == INSTANCE Inner
VARIABLE x
Init == x = I!B
Next == UNCHANGED x
Inv == x = 42
====
