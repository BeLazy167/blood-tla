---- MODULE Low ----
EXTENDS Integers
VARIABLE c
Val == c
Ok == (c' # c) \/ UNCHANGED c
====
