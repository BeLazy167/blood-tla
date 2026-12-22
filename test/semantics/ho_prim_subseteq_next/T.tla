---- MODULE T ----
Assign(Op(_, _), a, b) == Op(a, b)
VARIABLE x
Init == x = {}
Next == Assign(\subseteq, x', {1})
Inv == x = {}
====
