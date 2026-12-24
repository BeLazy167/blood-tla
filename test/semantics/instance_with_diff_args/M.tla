---- MODULE M ----
EXTENDS Naturals
CONSTANT w
RECURSIVE R(_)
R(n) == IF n = 0 THEN 0 ELSE w + R(n - 1)
Use == w + w
====
