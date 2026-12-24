// The function blood_tla_modules gives the address of the text that build.sh puts in the place of FILE.
        .section .rodata
text:   .incbin "FILE"
        .byte 0
        .text
        .globl blood_tla_modules
blood_tla_modules:
        leaq text(%rip), %rax
        ret
        .section .note.GNU-stack,"",@progbits
