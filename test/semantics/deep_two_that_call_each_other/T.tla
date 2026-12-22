---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE Even(_), Odd(_)
Even(n) == IF n = 0 THEN TRUE ELSE Odd(n - 1)
Odd(n) == IF n = 0 THEN FALSE ELSE Even(n - 1)
VARIABLES x, b
Init == x = 0 /\ b = TRUE
Next == x < 7 /\ x' = x + 1 /\ b' = Even(x')
Inv == b <=> x % 2 = 0
====
