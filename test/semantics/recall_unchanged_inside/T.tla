---- MODULE T ----
EXTENDS Integers, TLC, Sequences
VARIABLES x, y, z
Stays == SelectSeq(<<x, y>>, LAMBDA e : e > 0 /\ UNCHANGED y)
Init == x = 1 /\ y = 0 /\ z = <<>>
Next == x' = (x + 1) % 3 /\ y' \in {y, (y + 1) % 3} /\ z' = Stays
Inv == Len(z) < 2
====
