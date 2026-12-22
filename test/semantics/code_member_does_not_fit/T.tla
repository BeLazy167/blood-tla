---- MODULE T ----
EXTENDS Integers
VARIABLES x, s
Init == x = 1 /\ s = "a"
Next == x < 4 /\ x' = x + 1 /\ s' = <<"a", "b", "c", "d">>[x']
Inv == s # "e"
====
