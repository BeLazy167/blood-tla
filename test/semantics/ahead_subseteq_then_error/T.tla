---- MODULE T ----
\* An error in the invariant after a constant part of Next. How many states count depends on what was looked at last.
EXTENDS Naturals, TLC
VARIABLE x
Init == x \in {0, 1}
Next == ({1} \subseteq {1, 2}) /\ x' = x
Inv == [<<1>> EXCEPT !["a"] = 2] = <<1>>
====
