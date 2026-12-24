---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(a) == INSTANCE M WITH f <- [i \in 1..2 |-> Print(<<"fn", a, i>>, a + i)]
Init == x = F(10)!UseLazy /\ F(20)!UseWhole
Next == x' = x
====
