---- MODULE T ----
EXTENDS Integers
VARIABLE x
RECURSIVE F1(_), F2(_), F3(_), F4(_), F5(_), F6(_), F7(_), F8(_), F9(_), F10(_), F11(_), F12(_), F13(_), F14(_), F15(_), F16(_), F17(_), F18(_), F19(_), F20(_), F21(_), F22(_), F23(_), F24(_)
F1(n) == IF n <= 0 THEN F2(n + 1) ELSE F1(n - 1)
F2(n) == IF n <= 0 THEN F3(n + 1) ELSE F2(n - 1)
F3(n) == IF n <= 0 THEN F4(n + 1) ELSE F3(n - 1)
F4(n) == IF n <= 0 THEN F5(n + 1) ELSE F4(n - 1)
F5(n) == IF n <= 0 THEN F6(n + 1) ELSE F5(n - 1)
F6(n) == IF n <= 0 THEN F7(n + 1) ELSE F6(n - 1)
F7(n) == IF n <= 0 THEN F8(n + 1) ELSE F7(n - 1)
F8(n) == IF n <= 0 THEN F9(n + 1) ELSE F8(n - 1)
F9(n) == IF n <= 0 THEN F10(n + 1) ELSE F9(n - 1)
F10(n) == IF n <= 0 THEN F11(n + 1) ELSE F10(n - 1)
F11(n) == IF n <= 0 THEN F12(n + 1) ELSE F11(n - 1)
F12(n) == IF n <= 0 THEN F13(n + 1) ELSE F12(n - 1)
F13(n) == IF n <= 0 THEN F14(n + 1) ELSE F13(n - 1)
F14(n) == IF n <= 0 THEN F15(n + 1) ELSE F14(n - 1)
F15(n) == IF n <= 0 THEN F16(n + 1) ELSE F15(n - 1)
F16(n) == IF n <= 0 THEN F17(n + 1) ELSE F16(n - 1)
F17(n) == IF n <= 0 THEN F18(n + 1) ELSE F17(n - 1)
F18(n) == IF n <= 0 THEN F19(n + 1) ELSE F18(n - 1)
F19(n) == IF n <= 0 THEN F20(n + 1) ELSE F19(n - 1)
F20(n) == IF n <= 0 THEN F21(n + 1) ELSE F20(n - 1)
F21(n) == IF n <= 0 THEN F22(n + 1) ELSE F21(n - 1)
F22(n) == IF n <= 0 THEN F23(n + 1) ELSE F22(n - 1)
F23(n) == IF n <= 0 THEN F24(n + 1) ELSE F23(n - 1)
F24(n) == IF n <= 0 THEN 1 ELSE F24(n - 1)
Init == x \in {0, 1}
Next == x' = (F1(x) + x) % 2
Inv == x \in {0, 1}
====
