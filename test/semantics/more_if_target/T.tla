---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == x'
Init == x = 1
Next == IF x = 1 THEN P = 2 ELSE x < 3 /\ P = x + 1
Inv == x # 3
====
