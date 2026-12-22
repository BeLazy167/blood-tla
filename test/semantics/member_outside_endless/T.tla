---- MODULE T ----
EXTENDS Integers
VARIABLES x
Even == {y \in Nat : y % 2 = 0}
Init == x = 6
Next == x > -4 /\ x' = x - 1
Inv == x \in Even \/ x % 2 = 1 \/ x = -2
====
