---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Op(a) == a = 1 \/ a = 1
Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ Op(1)
Inv == x < 2
====
