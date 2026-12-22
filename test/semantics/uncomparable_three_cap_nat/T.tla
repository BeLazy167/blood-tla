---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = ({1, <<1>>, "a"} \cap Nat)
Next == UNCHANGED x
Inv == TRUE
====
