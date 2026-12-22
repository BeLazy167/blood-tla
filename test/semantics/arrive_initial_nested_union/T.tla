---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = <<UNION {1}>>
Next == UNCHANGED x
Inv == TRUE
====
