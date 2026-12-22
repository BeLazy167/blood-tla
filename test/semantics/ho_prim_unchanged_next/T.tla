---- MODULE T ----
Apply(Op(_), a) == Op(a)
VARIABLE x
Init == x = 0
Next == Apply(UNCHANGED, x)
====
