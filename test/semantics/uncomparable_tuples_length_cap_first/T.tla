---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = ({<<1>>, <<1, 2>>, <<1, "a">>} \cap {<<1>>})
Next == UNCHANGED x
Inv == TRUE
====
