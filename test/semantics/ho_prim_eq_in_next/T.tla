---- MODULE T ----
Assign(Op(_, _), a, b) == Op(a, b)
VARIABLE x
Init == x = 0
Next == Assign(=, x', 1)
Inv == x = 0
====
