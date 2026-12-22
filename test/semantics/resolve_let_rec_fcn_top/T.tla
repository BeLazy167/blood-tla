---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == LET f[n \in 0..4] == IF n = 0 THEN 1 ELSE n * f[n - 1] IN f[4] = 24
====
