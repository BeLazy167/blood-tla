---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE v
Init == v = <<>>
Next == v' = [i \in {} |-> i] \/ v' = SubSeq(<<1>>, 2, 1) \/ v' = (<<>> \o <<>>)
====
