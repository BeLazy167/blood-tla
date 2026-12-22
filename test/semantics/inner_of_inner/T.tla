---- MODULE T ----
EXTENDS Integers
VARIABLE x
A == 42
LOCAL H == 7
---- MODULE Inner ----
C == A
---- MODULE Deep ----
D == A + C
====
J == INSTANCE Deep
B == J!D
====
I == INSTANCE Inner

Init == x = 0
Next == UNCHANGED x
Inv == I!B = 84
====
