---- MODULE T ----
VARIABLE x
Init == x = (CHOOSE s \in {"b", ".."} : TRUE)
Next == UNCHANGED x
Inv == x = "b"
====
