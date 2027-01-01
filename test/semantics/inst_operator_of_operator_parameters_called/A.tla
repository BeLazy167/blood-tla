---- MODULE A ----
EXTENDS Integers
VARIABLES x
O(a(_)) == x + a(1)
I(p) == INSTANCE B WITH F <- O
W == I(1)!V(3)
====
