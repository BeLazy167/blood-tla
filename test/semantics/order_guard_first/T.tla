---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x # 0 /\ 1 \div x > 0 /\ x' = 1 /\ y' = 0
====
