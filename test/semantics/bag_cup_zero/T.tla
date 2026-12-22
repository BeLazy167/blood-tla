---- MODULE T ----
EXTENDS Integers, Bags, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == ([a |-> 0] (+) [a |-> 2]) = [a |-> 2]
====
