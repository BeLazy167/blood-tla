---- MODULE Low ----
EXTENDS Integers
CONSTANT L
VARIABLE c
Q == L = 1
P == Q /\ [](c \in 0..5)
====
