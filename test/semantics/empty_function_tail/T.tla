---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
EmptyB == [i \in {} |-> 1]
Init == x = 0
Next == UNCHANGED x
Inv == [Tail(<<1>>) EXCEPT !["a"] = 5] = <<>>
====
