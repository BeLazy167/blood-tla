---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
CONSTANT N
Next == a' = (a + 1) % N
S == SF_a(Next)
E == [](ENABLED (a' = N + 7))
====
