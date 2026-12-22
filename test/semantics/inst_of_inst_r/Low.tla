---- MODULE Low ----
EXTENDS Integers
VARIABLE b
Act == b' = 1 - b
Fair == WF_b(Act)
Can == ENABLED (b' = 77)
Set == b' = 8
====
