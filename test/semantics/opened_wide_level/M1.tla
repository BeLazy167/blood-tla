---- MODULE M1 ----
EXTENDS Integers, TLC
VARIABLES c, u
K(p) == INSTANCE M2 WITH c <- 1, d <- p
Op(p) == IF \E z28 \in 0..2 : K(p)!Fun[1 % 3][1 % 4] % 3 # z28 THEN 1 ELSE 1
RECURSIVE Rec(_)
Rec(n) == IF n <= 0 THEN u ELSE Op(n - 1)
====
