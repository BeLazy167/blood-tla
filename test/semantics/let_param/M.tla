---- MODULE M ----
EXTENDS Naturals
VARIABLE w
Op(a) == LET G(b) == a * 10 + b + w[1] IN G(2) + G(w[2])
====
