---- MODULE T ----
EXTENDS Integers
VARIABLE x
ASSUME 0 \div (-2) = 0
Init == x = 0
Next == x' = x
====
