---- MODULE T ----
EXTENDS Integers, TLC, Sequences
VARIABLES x, z
Same(q) == SelectSeq(q, LAMBDA e : e > x) = <<2, 3>>
Init == x = 0 /\ z = <<FALSE>>
Next == x' = (x + 1) % 4 /\ (z' = <<Same(<<1, 2, 3>>)>> \/ (Same(<<1, 2, 3>>) /\ z' = <<x>>))
Inv == z # <<TRUE>>
====
