---- MODULE M ----
EXTENDS Naturals
VARIABLE w
Op(S) == \A a \in S : LET G(b) == a + b + w[1] IN G(2) > a
====
