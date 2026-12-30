# iphonesetup-app-skill

**Um guia e uma skill para levar seu próprio app do código ao iPhone.** Inclui criação, compilação, instalação, atualização e renovação da assinatura, com atenção à preservação dos dados.

A skill fornece um procedimento para assistentes compatíveis com `SKILL.md`. Os guias e exemplos também podem ser usados manualmente. Ela não é um instalador de aplicativos e não inclui um app iOS pronto.

[Começar](#começar) · [Escolher o caminho](#escolher-o-caminho) · [Instalar a skill](#instalar-a-skill) · [Guias e exemplos](#guias-e-exemplos) · [Limites e privacidade](#limites-e-privacidade)

## Começar

Você precisa de um iPhone, um cabo para o primeiro pareamento e uma Conta Apple. Para **compilar**, precisa também de macOS com Xcode completo, localmente ou em um ambiente remoto autorizado. Para **instalar pelo Windows**, precisa de um IPA já compilado e do Sideloadly com os componentes Apple compatíveis.

1. **Ainda não tem um projeto?** Peça ao assistente para criar o app e definir sua identidade, requisitos e testes. Em um Mac, uma opção inicial é criar um projeto iOS App no Xcode. Esta skill orienta a entrega; o código e os testes dependem do app desejado.
2. **Já tem o projeto?** Confira o [guia de compilação](references/build.md). Ele mostra um build local e uma alternativa opcional com GitHub Actions privado.
3. **Já tem um IPA?** Vá para [instalação e atualização](references/delivery.md). Verifique o pacote antes de selecioná-lo no Sideloadly.
4. **O app está perto de vencer?** Leia [renovação](references/delivery.md#renovar-a-assinatura). Normalmente você reutiliza o pacote existente e não precisa consumir outra compilação no CI.

## Escolher o caminho

| Sua situação | Caminho indicado |
|---|---|
| Tenho um Mac e o código | Xcode: desenvolver, testar e executar diretamente no iPhone. |
| Tenho Windows e um IPA do meu app | Sideloadly: assinar localmente e instalar. |
| Tenho Windows e só o código | Compilar em um Mac autorizado ou, opcionalmente, em Actions privado dentro do limite confirmado. Depois instalar o IPA. |
| Quero atualizar sem perder os dados | Preservar a identidade e instalar o novo build sobre o existente; testar a migração. |
| Quero manter o mesmo app funcionando | Renovar a assinatura pelo método de instalação, verificar a validade e abrir o app. |
| O iPhone às vezes desaparece do instalador por Wi-Fi | Investigar a descoberta e avaliar a recuperação opcional do serviço Apple no Windows. |

O Windows sozinho não executa o Xcode. Um arquivo gerado para o simulador do iPhone também não pode ser convertido em app de dispositivo apenas trocando sua extensão.

## Instalar a skill

Baixe este repositório como ZIP ou clone-o. A pasta `iphonesetup-app-skill` deve conter diretamente `SKILL.md`, `references`, `assets` e `scripts`. Ao extrair um ZIP, confira se não ficou uma pasta extra envolvendo a skill.

No Codex CLI e na extensão de IDE, copie essa pasta para uma das localizações de skills suportadas:

- Somente no projeto: `.agents/skills/iphonesetup-app-skill/`.
- Disponível para o usuário: `~/.agents/skills/iphonesetup-app-skill/`.

Confirme a descoberta no seletor de skills do cliente. Gravar a pasta não comprova que ela foi carregada. Para outro assistente, use o mecanismo equivalente descrito pelo próprio produto. [Documentação oficial de skills](https://learn.chatgpt.com/docs/build-skills).

Depois, peça uma tarefa concreta:

```text
Use $iphonesetup-app-skill para criar meu app pessoal de anotações.
Quero guardar os dados no aparelho. Verifique o ambiente disponível
e prepare uma primeira versão testável com instruções de instalação.
```

```text
Use $iphonesetup-app-skill para atualizar este app preservando os dados.
Já uso Sideloadly no Windows. Confira a identidade instalada,
gere o pacote pelo método existente e diferencie o que foi testado
do que ainda depende de verificação no iPhone.
```

```text
Use $iphonesetup-app-skill para renovar a assinatura do mesmo build.
Não há mudança no código. Verifique o cadastro de renovação deste app
e confirme o resultado no aparelho quando houver acesso.
```

## Recuperação opcional do Wi-Fi no Windows

Se o iPhone continua anunciado na rede, mas desaparece do instalador, pode ser útil recuperar o Apple Mobile Device Service. A skill **explica como preparar essa configuração**; ela não instala nem ativa monitoramento ao ser copiada.

O [procedimento completo](references/delivery.md#recuperação-opcional-do-wi-fi-no-windows) prevê checagens a cada cinco minutos e exige duas falhas consecutivas confirmadas, com o único iPhone pareado ainda reconhecido pelo Bonjour. A observação roda sem elevação; uma ação administrativa fixa pode reiniciar somente o serviço Apple. Há pausa durante operações e bloqueio de seis horas entre tentativas, inclusive quando falham. O monitor não força renovação da assinatura nem garante disponibilidade.

Exemplo de pedido ao agente:

```text
Use $iphonesetup-app-skill para configurar, nesta estação Windows,
a recuperação opcional da descoberta Wi-Fi deste app.
Verifique primeiro a compatibilidade, o pareamento de um único iPhone
e as ferramentas disponíveis, sem instalar dependências automaticamente.
Use checagens a cada 5 minutos e duas ocorrências consecutivas de
usbmux vazio com Bonjour mobdev2 reconhecendo o iPhone pareado.
Pause durante operações e imponha bloqueio de 6 horas por tentativa.
Separe a tarefa limitada da ação administrativa fixa, protegida e
restrita ao Apple Mobile Device Service. Valide as condições em modo
de observação antes de ativar; confira o resultado depois.
Não force renovação. Documente como pausar e remover a configuração.
```

Reiniciar esse serviço pode afetar outros apps que usam o mesmo iPhone. A configuração precisa considerar toda a estação, mesmo quando o pedido envolve um único app. Se não for possível comprovar as condições, mantenha o diagnóstico manual.

## Guias e exemplos

| Arquivo | Para que serve |
|---|---|
| [SKILL.md](SKILL.md) | Instruções que o assistente segue. |
| [Compilar e gerar o IPA](references/build.md) | Xcode, build local e Actions opcional com controle de custo. |
| [Instalar, atualizar e renovar](references/delivery.md) | Sideloadly no Windows, alternativa Xcode e solução de problemas. |
| [Ficha do app](assets/APP-RECORD.md) | Modelo para documentar comandos e entregas. |
| [Script de build](assets/build-unsigned.sh) | Exemplo macOS que gera IPA sem assinatura para assinatura local posterior. |
| [Workflow manual](assets/ios-unsigned.yml) | Exemplo a adaptar no repositório privado do app; não dispara neste repositório. |
| [Inspetor de IPA](scripts/inspect_ipa.py) | Confere checksum, estrutura, metadados, destino e extensões sem extrair o pacote. |

O inspetor requer Python 3.10 ou superior, sem bibliotecas adicionais. Na pasta da skill:

```powershell
python scripts/inspect_ipa.py --help
python scripts/inspect_ipa.py "MeuApp.ipa" --sha256-file "MeuApp.ipa.sha256"
```

No macOS, use `python3` no lugar de `python` se esse for o comando disponível. O segundo exemplo exige os arquivos reais produzidos pelo build; não há IPA incluído neste projeto.

## Limites e privacidade

A conta gratuita serve para testes pessoais com restrições: a Apple documenta até três apps por aparelho e perfis de sete dias. O número de App IDs também é limitado; extensões precisam ser consideradas. Recursos avançados podem exigir participação paga. Confira os limites atuais na [Apple](https://developer.apple.com/help/account/basics/about-your-developer-account).

O Sideloadly é um projeto de terceiros com suporte a renovação automática. O computador, o pareamento e a descoberta do iPhone precisam funcionar. Confirme cada renovação; o app pode vencer se essas condições falharem. Use apenas os downloads do [site oficial](https://sideloadly.io/).

Actions privado pode consumir franquia e gerar cobrança. O workflow limita tempo, concorrência e retenção, mas esses limites não garantem custo zero. Verifique a conta antes de executar. Mantenha o código privado quando essa for a intenção; não o torne público para conseguir compilação gratuita.

Nunca coloque Conta Apple, senha, segundo fator, identificador do aparelho, certificado, perfil de provisionamento, tokens, endereços internos ou logs sem revisão no repositório. A assinatura ocorre localmente nos exemplos. Guarde o IPA e a ficha preenchida com informações sensíveis em armazenamento privado.

## Validação e contribuição

Os exemplos dependem do projeto e precisam ser adaptados. A validação local de sintaxe e os testes do inspetor não equivalem a uma compilação em Xcode ou a uma instalação em aparelho. Para executar os testes:

```powershell
python -B -m unittest discover -s tests -v
```

Ao propor mudanças, inclua o cenário reproduzível, o resultado observado e os limites da verificação. Remova dados pessoais de logs e capturas. Requisitos externos mudam: confira os links oficiais antes de alterar os procedimentos.

Distribuído sob a [licença MIT](LICENSE).
