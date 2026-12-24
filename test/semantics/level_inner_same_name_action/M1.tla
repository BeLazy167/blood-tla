---- MODULE M1 ----
---- MODULE Inner ----
CONSTANT a
Op == a
====
J1 == INSTANCE Inner WITH a <- 1
====
