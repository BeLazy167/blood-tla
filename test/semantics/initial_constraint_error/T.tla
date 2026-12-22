---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
C == 1 \div x = 0
Inv == x = 0
====
