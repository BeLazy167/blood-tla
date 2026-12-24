---- MODULE T ----
EXTENDS Naturals, TLC, Sequences
VARIABLE x
D(Op(_)) == Op(1)
D2(Op(_)) == <<Op(1), Op(2), "d">>
E(Op(_, _), v) == <<Op(1, 2), v>>
I == INSTANCE M WITH F <- D, H <- E
I2 == INSTANCE M WITH F <- D2, H <- E
Init == x = 0
Next == x' = x
Inv == PrintT(<<I!V(5), I!W(6), I!P, I!Q(8)>>) /\ PrintT(<<I2!V(5), I2!W(6), I2!P, I2!Q(8)>>)
====
