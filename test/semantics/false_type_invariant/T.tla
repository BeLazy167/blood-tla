---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = {} /\ y = 0
Next == x' = {"bad"} /\ y' = y
Inv == x \subseteq {"good"}
====
