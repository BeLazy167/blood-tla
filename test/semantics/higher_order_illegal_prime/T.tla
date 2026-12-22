---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

     Apply(h(_), a) == h(a)
     P(y) == y'
     Q(h(_), a) == (Apply(h, a))'
     Bad == Q(P,x)
====
