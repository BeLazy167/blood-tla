---- MODULE T ----
EXTENDS Integers
VARIABLE x
Z == 1
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
USE ONLY DEF Z
====
