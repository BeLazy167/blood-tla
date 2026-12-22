---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = (CHOOSE s \in {"b", "42"} : TRUE)
Next == UNCHANGED x
Inv == x = "b"
Later == 42
====
