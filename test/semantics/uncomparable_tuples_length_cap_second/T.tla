---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = ({<<1>>} \cap {<<1>>, <<1, 2>>, <<1, "a">>})
Next == UNCHANGED x
Inv == TRUE
====
