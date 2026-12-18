[English](exercise.md) | [🇧🇷 Português (Brasil)](exercise.pt-BR.md)

# O rascunho foi salvo, mas a confirmação se perdeu

Seu grupo de estudos vai oferecer uma oficina de Python. Uma automação deve preparar **um rascunho por oficina** para uma pessoa revisar. O serviço recebe o pedido de gravação. Antes de chegar a resposta, a conexão cai.

Se você repetir o pedido, vai criar dois rascunhos?

## Delimite o trabalho

O exemplo usa uma oficina fictícia. O sistema de inscrições atribuiu a ela o identificador `OF-17`. Esse código permanece o mesmo se alguém mudar a sala.

| O que a automação pode fazer | O que fica com a equipe |
|---|---|
| Ler a ficha da oficina e consultar o rascunho dessa oficina. | Decidir qual informação usar quando houver divergência. |
| Criar o rascunho apenas se ainda não existir um com esse identificador. | Alterar um texto já salvo, aprovar e publicar o aviso. |

Uma função simples pode preencher o texto a partir da ficha. Se o grupo quiser experimentar um modelo para redigir o aviso, mantenha as permissões de gravação no serviço que recebe o texto.

## Decida o próximo passo

A automação preparou `Oficina de Python, sala 12.` para `OF-17`. Depois da falha, o que faria em cada situação?

| Caso | Resultado da consulta |
|---|---|
| A | Existe um rascunho de `OF-17` com o mesmo texto. |
| B | A consulta terminou com sucesso e não encontrou `OF-17`. |
| C | Existe um rascunho de `OF-17` com “sala 14”. |
| D | O serviço continua indisponível. |

<details>
<summary>Conferir as decisões e os motivos</summary>

- **A.** Reutilize o rascunho. Confirme que há uma única cópia e encerre a tentativa.
- **B.** Tente criar o rascunho com a mesma chave `OF-17`. O serviço precisa verificar a condição de criação e gravar em uma única operação. Se outra pessoa salvou um texto nesse intervalo, consulte o registro e siga A ou C.
- **C.** Preserve “sala 14” e peça à equipe que confira a sala. Repetir a versão antiga poderia apagar uma correção.
- **D.** Registre a tarefa como pendente. Combine um limite de tentativas e encaminhe o caso à equipe se a indisponibilidade persistir. Uma falha de consulta deixa o estado desconhecido.

Em todos os casos, o envio do aviso continua a cargo da equipe. A decisão de reaproveitar o resultado quando o mesmo pedido chega duas vezes é um exemplo de **idempotência**.

</details>

## Simule a repetição

Com Python 3 instalado, execute o [exemplo local](examples/drafts.py) na pasta do repositório.

```bash
python3 examples/drafts.py
```

A saída esperada é `recovered` (recuperado), `created` (criado) e `review` (revisão). O exemplo descarta a primeira resposta de propósito e simula as decisões A, B e C em memória. Ele roda em um único processo, sem acesso a serviços externos. Quando o processo termina, os dados desaparecem. Em um serviço compartilhado, a proteção contra duas gravações simultâneas precisa estar no armazenamento, por exemplo com uma chave única por oficina.

**Teste de saída.** Como você demonstraria que a automação gerou o aviso certo? Confira o número de rascunhos por identificador, o texto preservado e o histórico de ações. A confirmação de que a tarefa terminou, sozinha, deixa essas perguntas em aberto.

[Checklist do projeto](project-checklist.pt-BR.md) · [Leituras sobre avaliação](agent-design.pt-BR.md#avaliação) · [Voltar ao guia](README.pt-BR.md)


[Início](README.pt-BR.md)
