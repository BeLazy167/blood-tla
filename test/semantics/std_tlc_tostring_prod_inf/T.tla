---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == ToString(Nat \X {1}) = "Nat \\X {1}"
====
