---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
L(p) == INSTANCE Low WITH c <- (IF x = p THEN 1 ELSE x % 2)
P1 == [][L(0)!SqStep]_x
P2 == []<><<L(1)!AngStep>>_x
====
