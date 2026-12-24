---- MODULE Mid ----
EXTENDS Naturals
VARIABLE y
K(a) == INSTANCE Inner WITH w <- y
Check == ENABLED (K(1)!Step)
====
