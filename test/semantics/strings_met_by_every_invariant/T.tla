---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 3 /\ x' = x + 1
Inv == ("p" \o ToString(x)) /= "never"
====
