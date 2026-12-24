---- MODULE M1 ----
EXTENDS Integers, TLC
CONSTANTS c, u
CONSTANT F(_)
L == INSTANCE M2 WITH c <- IF LET z36(z37) == c IN z36(c) + z36(1) \in {1 : z35 \in 0..2} THEN 1 ELSE c, d <- 1, F <- LAMBDA aa : F(aa)
====
