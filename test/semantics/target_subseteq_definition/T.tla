---- MODULE T ----
EXTENDS Integers
VARIABLE x
P == x'
Init == x = {}
Next == P \subseteq {1}
Inv == x = {}
====
