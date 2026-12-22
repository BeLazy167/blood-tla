---- MODULE T ----
Assign(Op(_, _), a, b) == Op(a, b)
VARIABLE x
Init == Assign(=, x, 0)
Next == UNCHANGED x
====
