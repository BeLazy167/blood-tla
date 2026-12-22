---- MODULE T ----
\* A constant filter that TLC keeps lazy prints when it is listed for the first time.
EXTENDS TLC
VARIABLE x
S == {s \in SUBSET {1} : PrintT(s)}
Init == x \in S
Next == x' = x
====
