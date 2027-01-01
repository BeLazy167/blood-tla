---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == x' = 0
RECURSIVE R(_)
R(h) == IF h = 0 THEN <>(x = 1) ELSE SelectSeq(<<1>>, LAMBDA k : R(1)) = <<>>
====
