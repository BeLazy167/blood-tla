---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = ([1 -> {}] = {})
Next == UNCHANGED x
====
