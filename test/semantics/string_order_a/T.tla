---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
First == "aqb"
Pick == CHOOSE s \in {"zqb", "aqb"} : TRUE
Init == x = <<>> /\ y = 0
Next == y = 0 /\ x' = Pick /\ y' = 1
Inv == y = 0 \/ PrintT(<<"chosen", x>>)
====
