---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, a, b, c, d, e, f
rest == <<a, b, c, d, e, f>>
Init == x = 0 /\ y = 0 /\ a = 1 /\ b = 2 /\ c = 3 /\ d = 4 /\ e = 5 /\ f = 6
\* 17,161 states of 4 words when each value takes 32 bits: more than the memory that the states begin with
Next == \/ x < 130 /\ x' = x + 1 /\ UNCHANGED <<y, rest>>
        \/ y < 130 /\ y' = y + 1 /\ UNCHANGED <<x, rest>>
Inv == x + y < 300
====
