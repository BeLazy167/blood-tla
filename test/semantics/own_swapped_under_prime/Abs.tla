---- MODULE Abs ----
\* Two variables change their names in the instance. Inside the ENABLED each is one of its own, so x' there is not the y' of the spec.
EXTENDS Integers
VARIABLES x, y
RECURSIVE Down(_, _)
Down(n, v) == IF n <= 0 THEN v ELSE Down(n - 1, v)
RECURSIVE Own(_)
Own(n) == IF n <= 0 THEN x' ELSE Own(n - 1)
RECURSIVE Now(_)
Now(n) == IF n <= 0 THEN x ELSE Now(n - 1)
P == [][ENABLED (x' = 7 /\ y' = 2 /\ (Now(2))' = 7 /\ (Now(y))' = 7)]_x
====
