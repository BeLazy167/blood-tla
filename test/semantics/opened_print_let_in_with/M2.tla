---- MODULE M2 ----
EXTENDS Integers, TLC
CONSTANTS c, d
CONSTANT F(_)
Ap(G(_), a) == IF c \in {d : z24 \in 0..2} THEN 1 ELSE a
====
