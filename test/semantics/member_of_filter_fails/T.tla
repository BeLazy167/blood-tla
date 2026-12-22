---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q
Good == {s \in Seq(0..3) : 6 \div s[1] > 0}
Init == q = <<2>>
Next == \E x \in 0..1 : q' = <<x>> /\ q \in Good
====
