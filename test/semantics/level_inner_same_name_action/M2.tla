---- MODULE M2 ----
VARIABLE v
---- MODULE Inner ----
CONSTANT a
Op == a'
====
J2 == INSTANCE Inner WITH a <- v'
====
