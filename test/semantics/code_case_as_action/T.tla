---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == CASE x < 2 -> (x' = x + 1 /\ y' = y)
          [] x = 5 -> (x' = 0 /\ y' = 1)
          [] x > 1 /\ x < 4 -> ((x' = x + 1 /\ y' = 1) \/ (x' = 5 /\ y' = 0))
====
