---- MODULE unreached ----
\* The search never gets to what fails, prints, takes for ever or makes a new string. The analysis looks at all of it
\* twice and must leave nothing behind: the order of the two strings below is that of their making.
EXTENDS Naturals, Sequences, TLC
VARIABLES x, n
RECURSIVE Slow(_)
Slow(k) == IF k = 0 THEN 1 ELSE Slow(k - 1) + Slow(k - 1)
Never == \E y \in {n} : y > 5
Made(s) == IF s = "b" THEN "z" \o "2" ELSE "z" \o "1"
Init == x = "b" /\ n = 0
Next == /\ n' = IF Never THEN [a |-> 1 \div 0, b |-> 2].b ELSE (n + 1) % 4
        /\ IF Never THEN x' = "b" /\ PrintT(1 \div 0) /\ Slow(60) = 1 /\ Print("never", TRUE) /\ Assert(FALSE, "z1") /\ ToString(1 \div 0) = "z1"
           ELSE x' = IF n = 0 THEN "b" ELSE x
        /\ n = 1 => PrintT(CHOOSE s \in {Made("b"), Made("a")} : TRUE)
====
