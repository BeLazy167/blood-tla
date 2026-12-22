---- MODULE T ----
EXTENDS Integers
VARIABLE x
Z == 1
USE ONLY Z
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
