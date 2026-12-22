---- MODULE T ----
EXTENDS Integers
SmallNat == 0..2
VARIABLE x
Init == x \in Nat
Next == UNCHANGED x
Inv == x \in 0..2
====
