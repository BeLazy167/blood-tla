---- MODULE T ----
VARIABLE x
Init == x = (LET f[a \in f] == 1 IN 0)
Next == UNCHANGED x
====
