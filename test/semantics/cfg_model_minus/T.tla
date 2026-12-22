---- MODULE T ----
EXTENDS Integers
CONSTANT N
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == N # 1
====
