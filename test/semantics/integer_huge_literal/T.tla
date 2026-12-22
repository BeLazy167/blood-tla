---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == IF x = 0 THEN TRUE ELSE 9223372036854775808 = 0
====
