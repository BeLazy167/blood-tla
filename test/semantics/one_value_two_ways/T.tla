---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = <<1>> /\ y = 0
Next == \/ y = 0 /\ x' = <<1, 1>> /\ y' = 1
        \/ y = 0 /\ x' = Append(x, 1) /\ y' = 1
        \/ y = 0 /\ x' = [i \in 1..2 |-> 1] /\ y' = 1
====
