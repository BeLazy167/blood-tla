---- MODULE M ----
EXTENDS Naturals
CONSTANT f
UseLazy == f[1] + f[1] + f[2]
UseWhole == (f = f) /\ (f[1] > 0) /\ (f[1] > 0)
====
