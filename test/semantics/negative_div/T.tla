---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = (-7) \div 2 /\ y' = (-7) % 2
Inv == x = 0 \/ PrintT(<<"div mod", x, y>>)
====
