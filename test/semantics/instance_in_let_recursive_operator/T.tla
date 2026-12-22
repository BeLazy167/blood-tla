---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE RecOp(_)
RecOp(n) == LET I == INSTANCE Part WITH v <- x, c <- n IN IF n = 0 THEN I!P = x ELSE RecOp(n - 1) /\ I!P = x + n
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == RecOp(2)
====
