---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == ToString([Nat -> {1}]) = "[Nat -> {1}]"
====
