---- MODULE T ----
\* v is a sequence at first and a number in the end, which has no length.
EXTENDS Integers, Sequences
VARIABLES v, n, x
Init == v = <<>> /\ n = 0 /\ x = 0
Next ==
  /\ x < 5 /\ x' = x + 1
  /\ n' = Len(v)
  /\ \/ x < 3 /\ v' = <<x, v>>
     \/ x = 3 /\ v' = 5
====
