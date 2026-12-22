---- MODULE T ----
EXTENDS Integers
VARIABLES t, x
Init == t = <<{0, 1}, 0>> /\ x = 0
Next == \/ x < 2 /\ x' = x + 1 /\ t' = <<0..1, x>>
        \/ x = 2 /\ t = <<0..1, 1>> /\ x' = 3 /\ t' = t
        \/ x = 2 /\ <<0..1, x>> # <<{0, 1}, 1>> /\ x' = 4 /\ t' = [t EXCEPT ![1] = 0..x]
        \/ x = 1 /\ <<0..1, 2>>[x] = {0, 1} /\ x' = 5 /\ t' = t
====
