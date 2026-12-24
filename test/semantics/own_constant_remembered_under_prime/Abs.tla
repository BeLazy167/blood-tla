---- MODULE Abs ----
EXTENDS Integers, TLC
VARIABLE a
\* The evaluator works out this set for generated code, which remembers it. Under the prime a is a variable of its own, not the 0 of the WITH.
Can == ENABLED (a' = 1 /\ (DOMAIN (a :> 2))' = {1})
====
