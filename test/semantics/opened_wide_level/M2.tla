---- MODULE M2 ----
EXTENDS Integers, TLC
VARIABLES c, d
N(p) == INSTANCE M3 WITH c <- 1, e <- (LET z10(z11) == d IN z10(c) + z10(1)) * 3
Fun[i \in 0..2] == IF 1 \in N(1)!Rec(i) % 4 THEN 1 ELSE 1
====
