---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x \in 1..70000
Next == x' = x
Inv == x > 0
====
