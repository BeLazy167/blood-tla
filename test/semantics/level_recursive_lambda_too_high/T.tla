---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == x' = 0
RECURSIVE R(_)
R(h) == IF h = 0 THEN TRUE ELSE SelectSeq(<<1>>, LAMBDA k : <>(x = 1)) = R(0)
====
