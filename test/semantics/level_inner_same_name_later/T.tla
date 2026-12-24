---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
---- MODULE Inner ----
Op1 == 1
====
I == INSTANCE M
J == INSTANCE Inner
Init == x = J!Op1 + I!Foo
Next == x' = x
====
