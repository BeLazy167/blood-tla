---- MODULE T ----
VARIABLE x
H(p) == L:: p'
I == INSTANCE M WITH F <- H
Init == x = 0
Next == x' = x
====
