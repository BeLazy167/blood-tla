---- MODULE T ----
EXTENDS Integers
CONSTANT m1
VARIABLES t, n
Init == t = <<0, 0>> /\ n = 0
Next == \/ n < 2 /\ n' = n + 1 /\ t' = [t EXCEPT ![n + 1] = n]
        \/ n = 2 /\ t' = [t EXCEPT ![m1] = 1] /\ n' = 3
====
