---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F[i \in 0..3] == IF i = 0 THEN x ELSE F[i - 1]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[3] # 2
====
