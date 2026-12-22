---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
S == 1 \* aR == 2
Inv == R = 2
====
