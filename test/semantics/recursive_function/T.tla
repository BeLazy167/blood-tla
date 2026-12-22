---- MODULE T ----
EXTENDS Integers
VARIABLE x
f[i \in 0..3] == IF i = 0 THEN 0 ELSE f[i-1] + 1
Init == x = f[3]
Next == UNCHANGED x
Inv == x = 3
====
