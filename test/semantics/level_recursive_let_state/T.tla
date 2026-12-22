---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == LET RECURSIVE G(_)
           G(n) == IF n = 5 THEN x = 0 ELSE IF n = 0 THEN FALSE ELSE G(n - 1) IN G(2)
====
