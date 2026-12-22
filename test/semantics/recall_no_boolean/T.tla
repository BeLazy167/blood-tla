---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, r
Pick(y) == IF y > 2 THEN 5 ELSE y > 0
Init == x = 0 /\ r = <<>>
Next == x' = x + 1 /\ r' = SelectSeq(<<1, x, 2>>, LAMBDA e : e # x /\ Pick(x))
Inv == Len(r) < 3
====
