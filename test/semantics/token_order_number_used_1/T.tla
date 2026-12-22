---- MODULE T ----
VARIABLE x
N == 1
Init == x = (CHOOSE s \in {"b", "1"} : TRUE)
Next == UNCHANGED x
Inv == x = "b"
====
