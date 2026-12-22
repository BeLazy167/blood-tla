---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == y' = y /\ (IF x = 0 THEN x' = 5 ELSE x' = 1 \/ x' = 1 \div 0)
Inv == x # 1
Al == [z |-> x]
====
