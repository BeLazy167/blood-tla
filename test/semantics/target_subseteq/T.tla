---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = {}
Next == x' \subseteq {1}
Inv == x = {}
====
