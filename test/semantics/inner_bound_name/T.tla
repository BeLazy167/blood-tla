---- MODULE T ----
EXTENDS Integers
VARIABLE x
a == 5
---- MODULE Inner ----
B == \A a \in {1} : a = 1
====
I == INSTANCE Inner

Init == x = 0
Next == UNCHANGED x
Inv == I!B
====
