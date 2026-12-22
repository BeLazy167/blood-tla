---- MODULE Part ----
EXTENDS Integers
    CONSTANT c
    VARIABLE y
    Proj == (y + c) % 3
    Shift(a) == (a + c) % 3
    Hidden == y
    Read == c
====
