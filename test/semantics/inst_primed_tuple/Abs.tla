---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
P == [](ENABLED (b < 5 /\ a' = 1 /\ <<a, 2>>' = <<1, 2>>))
Q == [](~ENABLED (b < 5 /\ a' = 0 /\ <<a, 2>>' = <<1, 2>>))
====
