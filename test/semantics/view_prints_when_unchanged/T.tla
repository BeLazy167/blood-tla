---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLES x
Init == x = 0
Next == x' = x
View == IF PrintT(x) THEN x ELSE x
====
