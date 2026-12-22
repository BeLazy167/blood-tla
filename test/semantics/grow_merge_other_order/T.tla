---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE m
Init == m = <<>>
Next == \E k \in {"a", "b", "c"}, v \in 0..1 : m' = m @@ (k :> v)
Inv == \A k \in DOMAIN m : m[k] \in 0..1
====
