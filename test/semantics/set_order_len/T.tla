---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Pick == <<CHOOSE s \in {{3}, {1, 2}, {}} : s # {}, CHOOSE t \in {<<2>>, <<1, 5>>} : TRUE>>
Init == x = <<>> /\ y = 0
Next == y = 0 /\ x' = Pick /\ y' = 1
Inv == y = 0 \/ PrintT(<<"chosen", x>>)
====
