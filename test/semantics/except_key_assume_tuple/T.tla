---- MODULE T ----
CONSTANT m
ASSUME [<<1>> EXCEPT ![m] = 2] = <<1>>
VARIABLE x
Init == x = 0
Next == x' = x
====
