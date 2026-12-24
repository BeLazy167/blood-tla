---- MODULE M ----
EXTENDS Naturals
VARIABLE w
RECURSIVE R(_)
R(a) == LET G(b) == a * 10 + b + w[1] IN IF a = 0 THEN G(1) ELSE G(R(a - 1) % 10)
====
