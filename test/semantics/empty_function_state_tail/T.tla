---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = <<1>>
Next == x' = IF x = <<>> THEN [x EXCEPT !["a"] = 1] ELSE Tail(x)
Inv == TRUE
====
