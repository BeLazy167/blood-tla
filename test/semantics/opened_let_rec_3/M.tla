---- MODULE M ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE c
Op(b) == LET RECURSIVE g(_)
          g(a) == IF a = 0 THEN c ELSE g(a - 1) + 1 IN b + (g(3))
====
