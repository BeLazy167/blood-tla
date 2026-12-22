---- MODULE Sub ----
EXTENDS Naturals
CONSTANT c
A == c + 1
---- MODULE Inner ----
B == A + c
====
K == INSTANCE Inner
Get == K!B
====
