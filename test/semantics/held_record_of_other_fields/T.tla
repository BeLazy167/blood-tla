---- MODULE T ----
\* The record has as many fields as the one before it, but other names.
EXTENDS Integers, Sequences
VARIABLES h, r, x
Init == h = <<[n |-> 0, w |-> 1]>> /\ r = [n |-> 1, w |-> 3] /\ x = 0
Next ==
  /\ x < 5 /\ x' = x + 1
  /\ r' = Head(h)
  /\ \/ x = 3 /\ h' = <<[m |-> 1, w |-> 2]>>
     \/ x # 3 /\ h' = <<[n |-> x, w |-> x + 1]>>
====
