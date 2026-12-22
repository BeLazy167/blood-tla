---- MODULE Part ----
CONSTANT Op(_)
VARIABLE v
A == v' = 1 /\ Op(v') = Op(1)
B == Op({v' : i \in {1}}) = Op({1})
C == Op(Op(v')) = Op(1)
D(p) == Op(p)
E == D(v') = 1
====
