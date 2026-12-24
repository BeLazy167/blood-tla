---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
---- MODULE Inner ----
RECURSIVE R(_)
R(a) == IF a = 0 THEN TRUE ELSE LET RECURSIVE l(_)
                                    l(p) == IF p = 0 THEN TRUE ELSE <<x = 1>>_(a)
                                IN l(a)
====
Init == x = 0
Next == x' = x
====
