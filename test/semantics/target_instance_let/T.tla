---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == LET J == INSTANCE Sub WITH v <- x IN J!P = 1
Inv == x = 0
====
