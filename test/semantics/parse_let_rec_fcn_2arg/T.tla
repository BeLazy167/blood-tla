---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == LET f[a \in 0..2, b \in 0..2] == IF a = 0 THEN b ELSE f[a - 1, b] + 1 IN f[2, 2] = 4
====
