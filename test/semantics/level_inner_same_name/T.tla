---- MODULE T ----
VARIABLE x
---- MODULE Inner ----
Op1 == 1
====
I == INSTANCE M
Init == x = I!Foo
Next == x' = x
====
