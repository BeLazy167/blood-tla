---- MODULE M ----
EXTENDS Naturals
VARIABLE w
Ap(H(_), v) == H(v) + w[1]
Op(a) == LET G(b) == a * 10 + b + w[1] IN Ap(G, 2)
====
