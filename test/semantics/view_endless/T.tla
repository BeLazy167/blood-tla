---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == x = 0
V == IF x = 0 THEN {n \in Nat : n > x} ELSE {}
====
