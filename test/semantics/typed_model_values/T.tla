---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS m, n
VARIABLE x
Init == x = m
Next == x' = n /\ x # n
====
