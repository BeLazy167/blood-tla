---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x \subseteq {1}
Next == x' = {}
Inv == x = {}
====
