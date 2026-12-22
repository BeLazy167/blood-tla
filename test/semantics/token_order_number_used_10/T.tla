---- MODULE T ----
VARIABLE x
N == 10
Init == x = (CHOOSE s \in {"b", "10"} : TRUE)
Next == UNCHANGED x
Inv == x = "b"
====
