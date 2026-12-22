---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = (CHOOSE s \in {"b", "0"} : TRUE)
Next == UNCHANGED x
Inv == x = "b"
====
