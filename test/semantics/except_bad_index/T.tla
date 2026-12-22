---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == [<<0>> EXCEPT ![3] = 1 \div x] = <<0>>
====
