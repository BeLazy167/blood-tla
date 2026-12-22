---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
f[n \in 0..10] == IF n < 2 THEN n ELSE f[n - 1] + f[n - 2]
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x < 10 /\ x' = x + 1 /\ y' = f[x + 1]
Inv == y = f[x]
====
