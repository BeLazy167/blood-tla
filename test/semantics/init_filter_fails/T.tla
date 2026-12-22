---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE f
Init == f \in {g \in [1..4 -> 0..3] : 6 \div (g[1] + g[4]) < 9}
Next == UNCHANGED f
====
