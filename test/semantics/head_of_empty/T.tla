---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = <<1>>
Next == x' = Tail(x) /\ Head(x) = Head(x)
====
