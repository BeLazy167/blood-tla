---- MODULE T ----
EXTENDS Integers
VARIABLES h1, h2, y
Init == ((h1 = 1 /\ h2 = 2) \/ (h1 = "a" /\ h2 = "b")) /\ y = 0
Next == h1' = h1 /\ h2' = h2 /\ y' = 1 - y
Inv == (h1 = h2) \/ (y = 0)
====
