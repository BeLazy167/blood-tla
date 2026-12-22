---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Q == a = 0
W == a = 1
N == a' = 1 - a
P == IF a = 1 THEN []<>W ELSE []<>Q
====
