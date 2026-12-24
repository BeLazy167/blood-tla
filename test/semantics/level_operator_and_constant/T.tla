---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
G(z) == z + 1
I == INSTANCE M WITH F <- G, c <- [](x = 0)
Init == x = 0
Next == x' = x
====
