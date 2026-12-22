---- MODULE T ----
EXTENDS Other
VARIABLE x
N == 42
Init == x = (CHOOSE s \in {"b", "42"} : TRUE)
Next == UNCHANGED x
Inv == x = "b"
====
