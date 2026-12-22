---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
P == [](ENABLED (IF a = 0 THEN a' = 4 ELSE CASE a = 1 -> a' = 5 [] OTHER -> FALSE))
====
