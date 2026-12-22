---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE Rep(_)
Rep(n) == IF n = 0 THEN "" ELSE Rep(n - 1) \o "z"
VARIABLES x, s
Init == x = 0 /\ s = ""
Next == x < 3 /\ x' = x + 1 /\ s' = Rep(x')
Inv == (CHOOSE t \in {s, "zz", "a"} : TRUE) # "q"
====
