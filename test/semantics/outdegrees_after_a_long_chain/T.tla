---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 0
\* 256 states with one new successor, then 20 with five: just enough for the 95th percentile
Next == \/ x < 256 /\ x' = x + 1
        \/ x \in 256..275 /\ x' \in {x + 1} \cup {x * 1000 + i : i \in 1..4}
====
