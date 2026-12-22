---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = [a |-> 0]
Next == x' = (IF DOMAIN x = {"a"} THEN [b |-> 0] ELSE [a |-> 0])
====
