# Circuito Linux (M7 + lista honesta)

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
> Compatibilidade oficial configurada de fábrica, sem promessa milagrosa.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

A compatibilidade Linux nativa do FreeBSD (Linuxulator) vem **ligada e
configurada de fábrica** — o usuário não configura nada — acompanhada da
**lista honesta**: funciona / funciona com ressalva / não funciona /
não testado, com versão e data do teste. Programa da lista aparece e abre
como programa comum, isolado pelo Guardião.

## Diagrama

```mermaid
flowchart TB
    A["Usuário pede programa Linux na loja"] --> B{"Lista honesta"}
    B -->|funciona| C["Instala e abre isolado<br/>pelo Guardião"]
    B -->|ressalva| D["Explica a ressalva<br/>usuário decide"]
    B -->|não funciona| E["Barra com explicação<br/>nunca quebra depois"]
    B -->|não testado| F["Diz que não foi testado<br/>sem promessa"]
```

## Passo a passo

1. Usuário pede o programa Linux na loja, como qualquer programa.
2. A loja consulta a lista honesta **antes** de instalar.
3. Funciona: instala e abre isolado. Ressalva: explica e o usuário decide.
   Não funciona: barra com explicação simples. Não testado: diz que não
   foi testado, sem promessa.
4. Falha inesperada vira mensagem simples e honesta, sem erro técnico cru,
   e o sistema continua usável.
5. A lista é atualizada a cada release só com o que foi provado.

## Falhas e volta atrás

Limite aparece **antes**, nunca depois: programa barrado não quebra na mão
do usuário. Quem mantém a compatibilidade é o fabricante; nossa parte é
configurar e declarar honestamente.

## Contratos e o que nunca pode

- Nunca prometer “roda tudo de Linux” (RI-05).
- Nunca anunciar item fora da lista honesta como se funcionasse.
- Programa Linux também roda isolado; lista honesta não fura o cofre.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-25…RF-28, RF-46; UC-06; CU-06, CU-12 | programa da lista abre sem configurar nada; barrado explica antes; lista confere contra evidências de teste |
