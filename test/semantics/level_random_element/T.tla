---- MODULE T ----
EXTENDS TLC
VARIABLE x
P == RandomElement([](x = 0))
Init == x = 0
Next == x' = x
====
