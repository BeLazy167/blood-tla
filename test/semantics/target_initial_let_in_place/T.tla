---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == (LET y == x IN y) = 1
Next == x' = 0
Inv == x = 0
====
