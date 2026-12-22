---- MODULE T ----
EXTENDS Integers
VARIABLE x
S == {1, 2}
T1 == {2}
Init == x = 0
Next == UNCHANGED x
Inv == S\T1 = {1}
====
