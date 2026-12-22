---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ <<a, 2>>' = <<1, 2>>))
Q == [](~ENABLED (a' = 0 /\ <<a, 2>>' = <<1, 2>>))
====
