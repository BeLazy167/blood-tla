---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 0
Next == Print("next", TRUE) /\ (x' = x + 1 \/ (x = 1 /\ Print("fails", TRUE) /\ x' = Head(<<>>)))
Inv == x < 2
====
