---- MODULE T ----
EXTENDS Naturals

VARIABLE x
Init == x = ({1, "a"} \cap {1})
Next == UNCHANGED x
====
