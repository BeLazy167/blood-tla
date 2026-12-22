---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' \in 0..4
A == x' <= x + 1
Inv == x # 3
====
