---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1, 2}
Next == x' = x
Inv == <<1, 1>> \in {1} \X UNION {{m \in Nat : TRUE}, {0, 1}}
====
