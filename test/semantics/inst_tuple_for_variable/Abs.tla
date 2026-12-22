---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
N == a' = <<a[2], 1 - a[1]>>
P == WF_a(N)
====
