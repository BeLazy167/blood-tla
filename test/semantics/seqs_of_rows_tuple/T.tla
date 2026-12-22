---- MODULE T ----
\* A tuple among the sets of a sequence is no set, although its members could be.
EXTENDS Integers, FiniteSets, Sequences
VARIABLES q, x, y
Init == q = <<{0}>> /\ x = 0 /\ y = 0
Next ==
  /\ x' = (x + 1) % 300
  /\ ( (x = 0 /\ Len(q) = 1 /\ q' = Tail(q) /\ y' = IF (Append(q, <<1>>))[2] = {1} THEN 1 ELSE 0)
    \/ (x > 0 /\ Len(q) < 2 /\ q' = Append(q, {x}) /\ y' = y) )
====
