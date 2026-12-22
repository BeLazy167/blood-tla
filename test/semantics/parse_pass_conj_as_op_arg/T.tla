---- MODULE T ----
Apply(Op(_, _), a, b) == Op(a, b)
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == ~Apply(/\, TRUE, FALSE)
====
