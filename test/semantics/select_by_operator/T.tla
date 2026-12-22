---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, k
Init == q = <<1, 2, 3, 2>> /\ k = 0
Without(c) == LET keep(x) == x # c IN SelectSeq(q, keep)
Next == \E c \in 1..3 : Len(Without(c)) > 0 /\ q' = Without(c) /\ k' = Head(Without(c))
Inv == q # <<2, 2>>
====
