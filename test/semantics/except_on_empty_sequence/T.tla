---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == [<<>> EXCEPT ![1] = 1 \div x] = <<>>
====
