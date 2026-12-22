---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
S == {ToString(<<x>>), "zz", ToString(<<9 - x>>)}
Next == x < 9 /\ x' = x + 1 /\ y' \in {0, y + 1}
\* The order of new strings decides which one CHOOSE takes
Inv == PrintT(<<x, y, CHOOSE s \in S : TRUE>>) /\ (x < 7 \/ y < 3)
====
