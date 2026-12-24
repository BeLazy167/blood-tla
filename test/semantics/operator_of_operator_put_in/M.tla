---- MODULE M ----
EXTENDS Naturals
CONSTANT F(_), H(_, _)
Ap(K(_), z) == K(z + 1)
V(a) == F(a)
W(a) == F(F(a))
P == Ap(F, 7)
Q(a) == H(a, a + 1)
====
