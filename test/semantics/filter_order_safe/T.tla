---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = {[t |-> "a"]}
Next == x < 1 /\ x' = 1 /\ y' = {m \in y : m.t = "b" /\ m.v > x}
====
