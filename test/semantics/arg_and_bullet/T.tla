---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Ap(Op(_, _), a, b) == Op(a, b)
Aq(Op(_), a) == Op(a)
Inv == 
  /\ TRUE
  /\ ~ Ap(/\, TRUE,
    FALSE)
====
