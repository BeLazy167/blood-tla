---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 0
Next == (Print("one", TRUE) /\ x' = x + 1) \/ (Print("two", TRUE) /\ x = 1 /\ x' = Head(<<>>))
Inv == IF x = 2 THEN Head(<<>>) = 1 ELSE TRUE
====
