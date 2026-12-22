---- MODULE T ----
Apply(Op(_, _), a, b) == Op(a, b)
VARIABLE x
Init == x = 0
Next == Apply(=>, x = 0, x' = 1)
Inv == x = 0
====
