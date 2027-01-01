---- MODULE A ----
EXTENDS Integers
VARIABLES x
O(a(_)) == x + 1
I(p) == INSTANCE B WITH F <- O
W == I(1)!V(3)
====
