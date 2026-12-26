---
title: Assembly language
genre: programming
---

## assembly

- [Assembly language in general](../assembly-language/) — why assembly is used, and how to embed it in higher-level languages
- [Assembly Languages](../assembly-language/) — comparison table across architectures
- `[Assembler](assembly/assembler.md)` — what an assembler is

### Architectures

- [x86](../assembly-language/)
- [x86-64](../assembly-language/)
- [ARM](../assembly-language/)
- [MIPS](../assembly-language/)
- [PowerPC](../assembly-language/)
- [SPARC](../assembly-language/)
- [RISC-V](../assembly-language/)
- [68k](../assembly-language/)
- [AVR](../assembly-language/)
- [PIC](../assembly-language/)
- [Z80](../assembly-language/)
- [6502](../assembly-language/)
- [8051](../assembly-language/)
- [SH-4](../assembly-language/)
- [VAX](../assembly-language/)
- [Alpha](../assembly-language/)
- [System/360](../assembly-language/)
- [TMS320](../assembly-language/)
- [SHARC](../assembly-language/)
- [SSE/AVX](../assembly-language/)

## Assembly language in general

Assembly language serves several important purposes in computer programming and systems development, despite being considered low-level compared to modern high-level languages.


#### Hardware-Oriented


**Hardware Control**

- **Direct Interaction with Hardware:** Assembly language allows programmers to directly interact with a computer's hardware. This is essential for writing firmware, device drivers, and other low-level software where precise control over hardware components like CPU, memory, and peripherals is required.
- **Embedded Systems:** Many embedded systems, such as microcontrollers, are programmed using assembly language because of the need for tight control over the hardware and minimal use of resources.
- **Bootstrapping:** Assembly language is used for writing the initial code that runs when a computer is powered on, such as BIOS or firmware, which sets up the environment for the operating system to load.
- **Custom Instruction Sets:** When working with custom hardware or processors with non-standard instruction sets, assembly language is often required since there may not be a high-level language compiler available.

**System Software Development**

- **Operating Systems:** Assembly language is often used in developing operating systems, particularly for writing kernel code, boot loaders, and low-level routines that must run directly on the hardware without the overhead of a higher-level language.

#### Advantages of the Language Itself


**Efficiency**

- **Optimized Performance:** By controlling hardware directly, assembly language can achieve highly optimized performance, which is crucial in systems where efficiency and speed are critical (e.g., real-time systems, embedded systems).
- **Efficient Memory Usage:** It enables efficient use of memory and CPU resources, which is vital in resource-constrained environments, such as embedded systems or early computing platforms with limited memory and processing power.
- **Inline Assembly:** Some high-level languages allow embedding assembly code directly within the source code, giving programmers the ability to optimize specific parts of the code without writing an entire program in assembly.

**Granularity and Precision**

- **Fine-Grained Control:** Assembly language provides **detailed control** over the CPU’s operations, allowing programmers to optimize code down to individual instructions and cycles. This is useful in scenarios where the timing of operations must be finely tuned.
- **Critical Performance Sections:** In some high-performance applications, assembly language is used in conjunction with high-level languages like C or C++ **to write critical sections of code that require maximum performance**, such as algorithms used in cryptography, graphics rendering, or signal processing.
    - High-level programming languages which allow embedding assembly
        - 1. **C**
            - **Inline Assembly:** C allows embedding assembly code using the `asm` or `__asm__` keyword (GCC/Clang) or `_asm` (MSVC).
            - **Example:**
                
                ```c
                int sum(int a, int b) {
                    int result;
                    asm("add %1, %2; mov %0, %1" : "=r"(result) : "r"(a), "r"(b));
                    return result;
                }
                ```
                
        - 2. **C++**
            - **Inline Assembly:** Like C, C++ supports inline assembly using the `asm` or `__asm__` keyword.
            - **Example:**
                
                ```cpp
                int sum(int a, int b) {
                    int result;
                    __asm__ ("add %[a], %[b]\\n\\t"
                             "mov %[result], %[a]"
                             : [result] "=r" (result)
                             : [a] "r" (a), [b] "r" (b)
                             );
                    return result;
                }
                ```
                
        - 3. **Rust**
            - **Inline Assembly (Nightly):** Rust provides inline assembly with the `asm!` macro, available in the nightly compiler as of now.
            - **Example:**
                
                ```rust
                fn add(a: i32, b: i32) -> i32 {
                    let result: i32;
                    unsafe {
                        asm!(
                            "add {0}, {1}",
                            inout(reg) a => result,
                            in(reg) b,
                        );
                    }
                    result
                }
                ```
                
        - 4. **Swift**
            - **Inline Assembly (Limited):** Swift allows embedding assembly via the `__asm__` keyword, but it is platform-specific (e.g., ARM on Apple platforms).
            - **Example:**
                
                ```swift
                func add(_ a: Int, _ b: Int) -> Int {
                    var result: Int = 0
                    __asm__ (
                        "add %[result], %[a], %[b]"
                        : [result] "=r" (result)
                        : [a] "r" (a), [b] "r" (b)
                    )
                    return result
                }
                ```
                
        - 5. **Objective-C**
            - **Inline Assembly:** Since Objective-C is a superset of C, it supports inline assembly using `asm` or `__asm__`.
            - **Example:**
                
                ```objectivec
                int sum(int a, int b) {
                    int result;
                    __asm__ volatile("addl %%ebx, %%eax" : "=a"(result) : "a"(a), "b"(b));
                    return result;
                }
                ```
                
        - 6. **Go**
            - **Linking to Assembly Files:** Go does not natively support inline assembly, but it allows linking to external assembly files written in Go assembly syntax.
            - **Example:**
                - You write assembly in a separate `.s` file and call it from Go code.
        - 7. **D**
            - **Inline Assembly:** D language has a built-in `asm` block that allows embedding assembly code.
            - **Example:**
                
                ```c
                int sum(int a, int b) {
                    int result;
                    asm {
                        add EAX, EBX;
                        mov result, EAX;
                    }
                    return result;
                }
                
                ```
                
        - 8. **Nim**
            - **Inline Assembly:** Nim provides inline assembly through the `asm` statement.
            - **Example:**
                
                ```
                proc add(a: int, b: int): int =
                    asm """
                    add $1, $2
                    mov $0, $1
                    """[result, a, b]
                
                ```
                
        - 9. **Pascal (Delphi)**
            - **Inline Assembly:** Delphi (Object Pascal) supports inline assembly using the `asm` block.
            - **Example:**
                
                ```pascal
                function Add(A, B: Integer): Integer;
                asm
                  MOV EAX, A
                  ADD EAX, B
                end;
                ```
                
        - 10. **Ada**
            - **Inline Assembly:** Ada supports embedding assembly with the `Assembler` package.
            - **Example:**
                
                ```
                procedure Add is
                   A, B, Result : Integer;
                begin
                   Assembler ("ADD %0, %1", Output => Result, Inputs => (A, B));
                end Add;
                ```
                
- **Legacy Code Maintenance**
    - **Supporting Older Systems:** Many older systems and software were written in assembly language. Maintaining, updating, or integrating with these systems often requires knowledge of assembly.
- **Educational Value**
    - **Understanding Computer Architecture:** Learning assembly language helps programmers understand how computers execute instructions at the hardware level. This knowledge is foundational for understanding more complex concepts in computer science, such as operating systems, compilers, and CPU design.
    - **Debugging and Reverse Engineering:** Understanding assembly is crucial for debugging at the machine level, especially when dealing with crashes or security vulnerabilities. It is also used in reverse engineering software to understand how a program works internally.

### Common Mnemonics Reference

A general enumeration of common keywords and mnemonics used across assembly languages, categorized by type. The exact set varies by architecture (x86, ARM, MIPS, RISC-V, etc.).

#### 1. Data Movement Instructions

- `MOV` – Move data
- `PUSH` – Push to stack
- `POP` – Pop from stack
- `LOAD` / `LD` – Load from memory
- `STORE` / `ST` – Store to memory
- `LEA` – Load Effective Address
- `XCHG` – Exchange values

#### 2. Arithmetic Instructions

- `ADD` – Add
- `SUB` – Subtract
- `MUL` – Multiply
- `DIV` – Divide
- `INC` – Increment
- `DEC` – Decrement
- `NEG` – Negate

#### 3. Logical / Bitwise Instructions

- `AND` – Bitwise AND
- `OR` – Bitwise OR
- `XOR` – Bitwise XOR
- `NOT` – Bitwise NOT
- `SHL` – Shift left
- `SHR` – Shift right
- `SAR` – Arithmetic shift right
- `ROL` / `ROR` – Rotate bits

#### 4. Control Flow Instructions

- `JMP` – Unconditional jump
- `CALL` – Call subroutine
- `RET` – Return from subroutine
- `INT` – Software interrupt
- `HLT` – Halt execution
- `NOP` – No operation

#### 5. Conditional Branching (after CMP or TEST)

- `JE` / `JZ` – Jump if equal / zero
- `JNE` / `JNZ` – Jump if not equal / not zero
- `JG` / `JA` – Jump if greater / above
- `JL` / `JB` – Jump if less / below
- `JGE` / `JAE` – Jump if greater or equal / above or equal
- `JLE` / `JBE` – Jump if less or equal / below or equal
- `JC` / `JNC` – Jump if carry / no carry
- `JO` / `JNO` – Jump if overflow / no overflow

#### 6. Comparison / Testing

- `CMP` – Compare
- `TEST` – Bitwise AND without storing result

#### 7. Stack Instructions

- `PUSH` – Push to stack
- `POP` – Pop from stack
- `ENTER` – Setup stack frame
- `LEAVE` – Clean up stack frame

#### 8. Assembler Directives (non-executable, compiler instructions)

- `.DATA` – Data segment
- `.TEXT` – Code segment
- `.BSS` – Uninitialized data segment
- `.BYTE`, `.WORD`, `.DWORD` – Define data sizes
- `.GLOBAL` / `.GLOBL` – Declare global symbol
- `ORG` – Set memory offset
- `EQU` – Define constant
- `END` – End of program

#### 9. Register Names (vary by architecture)

- **x86**: `AX`, `BX`, `CX`, `DX`, `SI`, `DI`, `SP`, `BP`, `EAX`, `EBX`, `RAX` (64-bit), etc.
- **ARM**: `R0`–`R15`, `SP`, `LR`, `PC`
- **MIPS**: `$t0`–`$t9`, `$s0`–`$s7`, `$a0`–`$a3`, `$v0`, `$sp`, `$ra`
- **RISC-V**: `x0`–`x31`, aliases like `zero`, `ra`, `sp`, `a0`, `t0`, etc.

#### Example Line

```asm
MOV EAX, [EBX]     ; Move the value at memory address EBX into register EAX
```

## Assembly Languages

Title,Basic Architecture,Instruction Set,Special Architecture,Common processor,Applications
x86 Assembly Language,CISC,32-bit,,"AMD, Intel","General-purpose computing, servers, desktops, laptops"
x86-64 Assembly Language,,,,"AMD, Intel","Modern 64-bit computing, servers, desktops, laptops"
VAX Assembly Language,CISC,,,VAX processors by DEC,"Minicomputers, used primarily in the 1970s and 1980s"
System/360 Assembly Language,CISC,,,,Mainframe Computing
Z80 Assembly Language,CISC,8-bit,,Zilog Z80,"Early personal computers, calculators, and some embedded systems"
ARM Assembly Language,RISC,32-bit,,"ARM Cortex series, Apple M1/M2","Embedded systems, mobile devices, tablets, and some laptops"
MIPS Assembly Language,RISC,32-bit,,MIPS family processors,"Embedded systems, networking equipment, routers, and some older gaming consoles"
SPARC Assembly Language,RISC,,,Sun Microsystems SPARC processors,"Enterprise servers, workstations, and some embedded systems"
PowerPC Assembly Language,RISC,,,IBM PowerPC processors,"Embedded systems, older Apple computers, gaming consoles like the GameCube and PlayStation 3"
RISC-V Assembly Language,RISC,,,RISC-V processors,"Research, embedded systems, open-source hardware"
6502 Assembly Language,Other,8-bit,,6502 family,"Early personal computers (Apple II), embedded systems, gaming consoles (NES)"
68k Assembly Language,Other,16-bit,,Motorola 68000 series,"Older computers (Apple Macintosh), embedded systems, gaming consoles (Sega Genesis)"
AVR Assembly Language,Other,,Embedded Systems,AVR microcontrollers,"Embedded systems, particularly in hobbyist electronics like Arduino"
PIC Assembly Language,Other,,Embedded Systems,,Embedded Systems
8051 Assembly Language,,8-bit,Embedded Systems,,Embedded Systems
TMS320 Assembly Language,,,DSP Architectures,Texas Instruments TMS320 DSPs,"Signal processing, audio processing, telecommunications"
SHARC Assembly Language,,,DSP Architectures,,
SSE/AVX Assembly Language,,,Vector Processors,,
Alpha Assembly Language,,,,Alpha processors by DEC,"High-performance computing, workstations, servers"
SH-4 Assembly Language,,,,Hitachi SH-4,"Gaming consoles (Sega Dreamcast), embedded systems"

### x86 Assembly Language


Architecture: x86
Basic Architecture: CISC
Instruction Set: 32-bit
Common processor: AMD, Intel
Usage: General-Purpose Computing
Applications: General-purpose computing, servers, desktops, laptops

### x86-64 Assembly Language


Architecture: Intel 64, x86-64 (AMD64)
Common processor: AMD, Intel
Applications: Modern 64-bit computing, servers, desktops, laptops

### ARM Assembly Language


Architecture: ARM (Advanced RISC Machine)
Basic Architecture: RISC
Instruction Set: 32-bit
Common processor: ARM Cortex series, Apple M1/M2
Usage: General-Purpose Computing
Applications: Embedded systems, mobile devices, tablets, and some laptops

### MIPS Assembly Language


Architecture: MIPS (Microprocessor without Interlocked Pipeline Stages)
Basic Architecture: RISC
Instruction Set: 32-bit
Common processor: MIPS family processors
Usage: General-Purpose Computing
Applications: Embedded systems, networking equipment, routers, and some older gaming consoles

### PowerPC Assembly Language


Architecture: PowerPC
Basic Architecture: RISC
Common processor: IBM PowerPC processors
Applications: Embedded systems, older Apple computers, gaming consoles like the GameCube and PlayStation 3

### SPARC Assembly Language


Architecture: SPARC (Scalable Processor Architecture)
Basic Architecture: RISC
Common processor: Sun Microsystems SPARC processors
Applications: Enterprise servers, workstations, and some embedded systems

### RISC-V Assembly Language


Architecture: RISC-V
Basic Architecture: RISC
Common processor: RISC-V processors
Applications: Research, embedded systems, open-source hardware

### 68k Assembly Language


Architecture: Motorola 68000 (68k)
Basic Architecture: Other
Instruction Set: 16-bit
Common processor: Motorola 68000 series
Applications: Older computers (Apple Macintosh), embedded systems, gaming consoles (Sega Genesis)

### AVR Assembly Language


Architecture: AVR (Alf and Vegard's RISC processor)
Basic Architecture: Other
Special Architecture: Embedded Systems
Common processor: AVR microcontrollers
Usage: Embedded Systems
Applications: Embedded systems, particularly in hobbyist electronics like Arduino

### Z80 Assembly Language


Architecture: Zilog Z80
Basic Architecture: CISC
Instruction Set: 8-bit
Common processor: Zilog Z80
Applications: Early personal computers, calculators, and some embedded systems

### 6502 Assembly Language


Architecture: MOS Technology 6502
Basic Architecture: Other
Instruction Set: 8-bit
Common processor: 6502 family
Applications: Early personal computers (Apple II), embedded systems, gaming consoles (NES)

### SH-4 Assembly Language


Architecture: SuperH (SH-4)
Common processor: Hitachi SH-4
Applications: Gaming consoles (Sega Dreamcast), embedded systems

### VAX Assembly Language


Architecture: VAX (Virtual Address eXtension)
Basic Architecture: CISC
Common processor: VAX processors by DEC
Usage: Mainframe Computing
Applications: Minicomputers, used primarily in the 1970s and 1980s

### Alpha Assembly Language


Architecture: Alpha (DEC Alpha)
Common processor: Alpha processors by DEC
Applications: High-performance computing, workstations, servers

### TMS320 Assembly Language


Architecture: TMS320
Special Architecture: DSP Architectures
Common processor: Texas Instruments TMS320 DSPs
Applications: Signal processing, audio processing, telecommunications

## Assembly languages

## 6502 Assembly Language

# 6502 Assembly Language


Applications: Early personal computers (Apple II), embedded systems., gaming consoles (NES)
Architecture: MOS Technology 6502
Common processor: 6502 family


## 68k Assembly Language

# 68k Assembly Language


Applications: Older computers (Apple Macintosh), embedded systems., gaming consoles (Sega Genesis)
Architecture: Motorola 68000 (68k)
Common processor: Motorola 68000 series


## Alpha Assembly Language

# Alpha Assembly Language


Applications: High-performance computing, and workstations., servers
Architecture: Alpha (DEC Alpha)
Common processor: Alpha processors by DEC


## ARM Assembly Language

# ARM Assembly Language


Applications: Embedded systems, Mobile devices, and some laptops., tablets
Architecture: ARM (Advanced RISC Machine)
Common processor: ARM Cortex series, Apple M1/M2


## Assembly language in general

# Assembly language in general


詳細は `[assembly-language-in-general.md](../languages/assembly/assembly-language-in-general.md)` を参照。


### Hardware-Oriented


**Hardware Control**

**System Software Development**

### Advantages of the Language Itself


**Efficiency**

**Granularity and Precision**

- **Fine-Grained Control:** Assembly language provides **detailed control** over the CPU’s operations, allowing programmers to optimize code down to individual instructions and cycles. This is useful in scenarios where the timing of operations must be finely tuned.
- **Critical Performance Sections:** In some high-performance applications, assembly language is used in conjunction with high-level languages like C or C++ **to write critical sections of code that require maximum performance**, such as algorithms used in cryptography, graphics rendering, or signal processing.
    - High-level programming languages which allow embedding assembly
- **Legacy Code Maintenance**
    - **Supporting Older Systems:** Many older systems and software were written in assembly language. Maintaining, updating, or integrating with these systems often requires knowledge of assembly.
- **Educational Value**
    - **Understanding Computer Architecture:** Learning assembly language helps programmers understand how computers execute instructions at the hardware level. This knowledge is foundational for understanding more complex concepts in computer science, such as operating systems, compilers, and CPU design.
    - **Debugging and Reverse Engineering:** Understanding assembly is crucial for debugging at the machine level, especially when dealing with crashes or security vulnerabilities. It is also used in reverse engineering software to understand how a program works internally.

Translate the above or following sentence into English.


## Assembly Languages

Title,Architecture,Common processor,Applications
x86 Assembly Language,x86,"AMD, Intel","General-purpose computing, and servers., including desktops, laptops"
x86-64 Assembly Language,"Intel 64), x86-64 (AMD64","AMD, Intel","Modern 64-bit computing, and servers., including desktops, laptops"
ARM Assembly Language,ARM (Advanced RISC Machine),"ARM Cortex series, Apple M1/M2","Embedded systems, Mobile devices, and some laptops., tablets"
MIPS Assembly Language,MIPS (Microprocessor without Interlocked Pipeline Stages),MIPS family processors,"Embedded systems, and some older gaming consoles., networking equipment, routers"
PowerPC Assembly Language,PowerPC,IBM PowerPC processors,"Embedded systems, gaming consoles like the GameCube and PlayStation 3., older Apple computers"
SPARC Assembly Language,SPARC (Scalable Processor Architecture),Sun Microsystems SPARC processors,"Enterprise servers, and some embedded systems., workstations"
RISC-V Assembly Language,RISC-V,RISC-V processors,"Research, embedded systems., open-source hardware"
68k Assembly Language,Motorola 68000 (68k),Motorola 68000 series,"Older computers (Apple Macintosh), embedded systems., gaming consoles (Sega Genesis)"
AVR Assembly Language,AVR (Alf and Vegard's RISC processor),AVR microcontrollers,"Embedded systems, particularly in hobbyist electronics like Arduino."
Z80 Assembly Language,Zilog Z80,Zilog Z80,"Early personal computers, and some embedded systems., calculators"
6502 Assembly Language,MOS Technology 6502,6502 family,"Early personal computers (Apple II), embedded systems., gaming consoles (NES)"
SH-4 Assembly Language,SuperH (SH-4),Hitachi SH-4,"Gaming consoles (Sega Dreamcast), embedded systems."
VAX Assembly Language,VAX (Virtual Address eXtension),VAX processors by DEC,"Minicomputers, used primarily in the 1970s and 1980s."
Alpha Assembly Language,Alpha (DEC Alpha),Alpha processors by DEC,"High-performance computing, and workstations., servers"
TMS320 Assembly Language,TMS320,Texas Instruments TMS320 DSPs,"Signal processing, and audio processing., telecommunications"


## AVR Assembly Language

# AVR Assembly Language


Applications: Embedded systems, particularly in hobbyist electronics like Arduino.
Architecture: AVR (Alf and Vegard's RISC processor)
Common processor: AVR microcontrollers


## MIPS Assembly Language

# MIPS Assembly Language


Applications: Embedded systems, and some older gaming consoles., networking equipment, routers
Architecture: MIPS (Microprocessor without Interlocked Pipeline Stages)
Common processor: MIPS family processors


## PowerPC Assembly Language

# PowerPC Assembly Language


Applications: Embedded systems, gaming consoles like the GameCube and PlayStation 3., older Apple computers
Architecture: PowerPC
Common processor: IBM PowerPC processors


## RISC V Assembly Language

# RISC-V Assembly Language


Applications: Research, embedded systems., open-source hardware
Architecture: RISC-V
Common processor: RISC-V processors


## SH 4 Assembly Language

# SH-4 Assembly Language


Applications: Gaming consoles (Sega Dreamcast), embedded systems.
Architecture: SuperH (SH-4)
Common processor: Hitachi SH-4


## SPARC Assembly Language

# SPARC Assembly Language


Applications: Enterprise servers, and some embedded systems., workstations
Architecture: SPARC (Scalable Processor Architecture)
Common processor: Sun Microsystems SPARC processors


## TMS320 Assembly Language

# TMS320 Assembly Language


Applications: Signal processing, and audio processing., telecommunications
Architecture: TMS320
Common processor: Texas Instruments TMS320 DSPs


## Untitled(1)

## 6502 Assembly Language d28ca45c745a46d0adceac2236bb3ec1

# 6502 Assembly Language


Basic Architecture: Other
Instruction Set: 8-bit


## 68000 Assembly Language 6c26c23bf5314646a292d23d0799bb27

# 68000 Assembly Language


Basic Architecture: Other
Instruction Set: 16-bit


## 8051 Assembly Language e449a72a823f4774a387110377c3a5cd

# 8051 Assembly Language


Instruction Set: 8-bit
Special Architecture: Embedded Systems
Usage: Embedded Systems


## ARM Assembly Language 6d1bde301cec46dd878c6710c3a250c7

# ARM Assembly Language


Basic Architecture: RISC
Instruction Set: 32-bit
Usage: General-Purpose Computing


## AVR Assembly Language 31d4727a22814afe8b47c1eb9e40f564

# AVR Assembly Language


Basic Architecture: Other
Special Architecture: Embedded Systems
Usage: Embedded Systems


## MIPS Assembly Language e14fa0a2cc0241f68a9f2774f2bce1f8

# MIPS Assembly Language


Basic Architecture: RISC
Instruction Set: 32-bit
Usage: General-Purpose Computing


## PIC Assembly Language c0c9437169bb45a99412956a624fd066

# PIC Assembly Language


Basic Architecture: Other
Special Architecture: Embedded Systems
Usage: Embedded Systems


## PowerPC Assembly Language 9f19316d54ac4532b3f8ca98b0686f56

# PowerPC Assembly Language


Basic Architecture: RISC


## RISC V Assembly Language 2110b55591d1437790f067f4d3256d98

# RISC-V Assembly Language


Basic Architecture: RISC


## SHARC Assembly Language 0ac32a3254194622abd22a38474aa021

# SHARC Assembly Language


Special Architecture: DSP Architectures


## SPARC Assembly Language b8c98f417dc8454dbab64b68d987680e

# SPARC Assembly Language


Basic Architecture: RISC


## SSE AVX Assembly Language 3bfa422765d249fa9e936ea797ecdd41

# SSE/AVX Assembly Language


Special Architecture: Vector Processors


## System 360 Assembly Language b5bddb092b0047e68ee08c368fc71557

# System/360 Assembly Language


Basic Architecture: CISC
Usage: Mainframe Computing


## TMS320 Assembly Language 663bdf0627fd419f8f191f18a65ab980

# TMS320 Assembly Language


Special Architecture: DSP Architectures


## VAX Assembly Language ecb14ce2fcfa4d40b6a185d25a87c787

# VAX Assembly Language


Basic Architecture: CISC
Usage: Mainframe Computing


## x86 Assembly Language 9d8f5c4d68e44625af93927075f26d16

# x86 Assembly Language


Basic Architecture: CISC
Instruction Set: 32-bit
Usage: General-Purpose Computing


## Z80 Assembly Language b08f20bd11de48b085cc3f7e154dcba9

# Z80 Assembly Language


Basic Architecture: CISC
Instruction Set: 8-bit


## Untitled(2)

Title,Basic Architecture,Special Architecture,Instruction Set,Usage
x86 Assembly Language,CISC,,32-bit,General-Purpose Computing
VAX Assembly Language,CISC,,,Mainframe Computing
System/360 Assembly Language,CISC,,,Mainframe Computing
Z80 Assembly Language,CISC,,8-bit,
ARM Assembly Language,RISC,,32-bit,General-Purpose Computing
MIPS Assembly Language,RISC,,32-bit,General-Purpose Computing
SPARC Assembly Language,RISC,,,
PowerPC Assembly Language,RISC,,,
RISC-V Assembly Language,RISC,,,
6502 Assembly Language,Other,,8-bit,
68000 Assembly Language,Other,,16-bit,
AVR Assembly Language,Other,Embedded Systems,,Embedded Systems
PIC Assembly Language,Other,Embedded Systems,,Embedded Systems
TMS320 Assembly Language,,DSP Architectures,,
SHARC Assembly Language,,DSP Architectures,,
SSE/AVX Assembly Language,,Vector Processors,,
8051 Assembly Language,,Embedded Systems,8-bit,Embedded Systems


## Untitled(3)


## VAX Assembly Language

# VAX Assembly Language


Applications: Minicomputers, used primarily in the 1970s and 1980s.
Architecture: VAX (Virtual Address eXtension)
Common processor: VAX processors by DEC


## x86 Assembly Language

# x86 Assembly Language


Applications: General-purpose computing, and servers., including desktops, laptops
Architecture: x86
Common processor: AMD, Intel


## x86 64 Assembly Language

# x86-64 Assembly Language


Applications: Modern 64-bit computing, and servers., including desktops, laptops
Architecture: Intel 64), x86-64 (AMD64
Common processor: AMD, Intel


## Z80 Assembly Language

# Z80 Assembly Language


Applications: Early personal computers, and some embedded systems., calculators
Architecture: Zilog Z80
Common processor: Zilog Z80


- [ ] POSIX
- [ ] UNIX
- [ ] BSD
- [ ] types
- [ ] Free
- [ ] Net
- [ ] Dragonfly
## package managers
