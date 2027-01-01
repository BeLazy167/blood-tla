---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, f
Init == x = 0 /\ f = <<>>
Next == (x' = x + 1 /\ f' = f) \/ (x = 1 /\ x' = 9 /\ f' = [f EXCEPT !["a"] = 1])
Inv == IF x = 2 THEN Head(<<>>) = 1 ELSE TRUE
====
