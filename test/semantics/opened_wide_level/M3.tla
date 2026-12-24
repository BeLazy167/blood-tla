---- MODULE M3 ----
EXTENDS Integers, TLC
VARIABLES c, e
Rec(n) == IF n <= 0 THEN e ELSE 1
====
