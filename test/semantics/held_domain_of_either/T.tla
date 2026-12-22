---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets
VARIABLES q, n, d
Init == q = <<>> /\ n = 0 /\ d = {}
Next == n < 6 /\ n' = n + 1 /\ d' = DOMAIN q /\ q' = CASE n % 3 = 0 -> <<n, n * 300>> [] n % 3 = 1 -> [a |-> n, b |-> n * 77] [] OTHER -> Append(<<n>>, <<n>>)
Inv == n < 7 /\ (n > 3 => d # {})
====
