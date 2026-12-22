---- MODULE T ----
EXTENDS Integers
VARIABLE x
a^+ == a + 1
Init == x = 0
Next == x' = 1 /\ x^+' = 2
Inv == x \in {0, 1}
====
