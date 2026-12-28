# src — código da nossa camada (por módulo)

Um módulo por pasta, espelhando a etapa 5: M1 configuração · M2 instalador · M3 loja · M4 atualizador · M5 Guardião · M6 perfil KDE · M7 Linux · M8 Windows (Wine invisível). Código comentado didaticamente em português. Kernel/bootloader oficiais nunca entram aqui.

```mermaid
flowchart TB
    M1["M1 Configuração e contas"] --> B["Base oficial intocada"]
    M2["M2 Instalador"] --> M1
    M3["M3 Loja"] --> M5["M5 Guardião"]
    M4["M4 Atualizador"] --> M1
    M6["M6 KDE e elevação"] --> M5
    M7["M7 Linux invisível"] --> M5
    M8["M8 Wine invisível"] --> M5
```
