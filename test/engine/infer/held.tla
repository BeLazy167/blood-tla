---- MODULE held ----
\* What has no shape in place, and why.
EXTENDS Naturals, Sequences, TLC
CONSTANT none
VARIABLES n, kinds, domain, long, rows, inner
Init == n = 0 /\ kinds = 1 /\ domain = (1 :> 0) /\ long = none /\ rows = <<>> /\ inner = [i \in {"a", "b"} |-> ("x" :> 0)]
Next == /\ n' = (n + 7) % 1000
        /\ kinds' = IF n % 2 = 0 THEN "a" ELSE 1
        /\ domain' = IF n % 2 = 0 THEN (2 :> n) ELSE (1 :> n)
        /\ long' = IF n % 5 = 0 THEN none ELSE n
        /\ rows' = IF Len(rows) > 1 THEN <<>> ELSE Append(rows, [a |-> n, b |-> n])
        /\ inner' = [inner EXCEPT !["a"] = IF n % 2 = 0 THEN ("y" :> n) ELSE ("x" :> n), !["b"] = inner["a"]]
====
