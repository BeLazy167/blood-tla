---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Nl(a, b) == ENABLED a
Nl2(a, b) == Nl(b, a)
Id(P(_), c) == P(c)
Conj(a, b) == a /\ b
I == INSTANCE Part WITH O <- LAMBDA a, b : Id(LAMBDA c : ENABLED c, a)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
