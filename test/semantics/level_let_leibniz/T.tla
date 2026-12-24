---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
H(p) == LET a == p' IN a
I == INSTANCE M WITH F <- H
Init == x = 0
Next == x' = x
====
