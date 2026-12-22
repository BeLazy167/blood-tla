---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == x = 0
====
---- MODULE T ----
Foo == 42
====
