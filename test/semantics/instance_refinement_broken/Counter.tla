---- MODULE Counter ----
EXTENDS Integers
CONSTANT Max
VARIABLE n
Start == n = 0
Step == n < Max /\ n' = n + 1
Bounded == n \in 0..Max
Behave == Start /\ [][Step]_n
====
