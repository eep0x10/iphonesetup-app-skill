---
name: iphonesetup-app-skill
description: Criar, compilar, instalar, atualizar e renovar apps iOS pessoais, com Xcode no macOS ou IPA assinado localmente no Sideloadly, inclusive a partir do Windows.
---

# Apps pessoais no iPhone

Conduza a entrega desde o projeto até a verificação no aparelho. Preserve o framework, o método de build e a identidade instalada. Não suponha que o computador tenha macOS, Xcode, conta paga, serviços privados ou automações previamente configuradas.

## Escolher o fluxo

- **Criar ou modificar:** identifique projeto, revisão, esquema, versão mínima do iOS, Bundle ID e extensões. Defina o teste funcional e o canal de instalação. Use o procedimento existente para Swift, Flutter, React Native ou outro framework; gerar um projeto nativo pode ser uma etapa necessária.
- **Compilar ou gerar IPA:** leia [build e integração contínua](references/build.md). Xcode para iOS requer macOS. O Windows pode editar código e instalar um IPA pronto; não substitui Xcode na compilação nativa. Actions é uma opção para quem não possui Mac, sujeita a envio autorizado do código e à franquia/cobrança verificada.
- **Instalar, atualizar ou renovar:** leia [entrega e manutenção](references/delivery.md). Diferencie primeira instalação, novo build e renovação da assinatura do mesmo build.
- **Recuperar descoberta Wi-Fi no Windows:** quando solicitado, siga a [recuperação opcional](references/delivery.md#recuperação-opcional-do-wi-fi-no-windows). A skill documenta o procedimento; não instala um monitor. Configure-o somente para a estação autorizada: sondagem limitada a cada cinco minutos, duas ocorrências consecutivas de usbmux vazio com Bonjour mobdev2 reconhecendo o único iPhone pareado, pausa durante operações e bloqueio persistente de seis horas entre tentativas. Separe a tarefa de observação sem elevação de uma ação administrativa fixa, protegida e restrita ao Apple Mobile Device Service. Confira o resultado sem forçar renovação. Identidade ambígua, erro de sondagem ou atividade incerta impedem o reinício automático.
- **Registrar:** adapte a [ficha do app](assets/APP-RECORD.md). Deixe contas, aparelhos, assinaturas, credenciais e endereços internos em registro privado fora do controle de versão.

## Invariantes de entrega

1. Confira o estado real do projeto e a revisão do último build entregue. Preserve alterações de outras pessoas e dados existentes.
2. Mantenha conta, equipe, Bundle ID efetivo, grupos compartilhados e identificadores de extensões nas atualizações. Antes de mudar assinatura ou capabilities, avalie acesso ao contêiner de dados e Keychain. Não desinstale para resolver conflito de assinatura.
3. Confira os recursos e limites atuais da conta. Uma extensão pode exigir outro App ID e recursos indisponíveis para conta gratuita. Não remova widgets/extensões silenciosamente para fazer a instalação caber.
4. Em novo build, alinhe versão e número de build do app e das extensões; use build superior ao entregue. Teste migrações. Se houver backend, preserve compatibilidade com a versão que ainda está instalada.
5. Gere artefato para dispositivo, não para simulador. Compare revisão e SHA-256 da origem confiável e confira conteúdo, identificadores, versões e extensões. O [inspetor](scripts/inspect_ipa.py) faz verificações estruturais; não comprova assinatura, segurança do código ou funcionamento.
6. Instale sobre o app existente e confira abertura, versão/build, dados e extensões no aparelho. Simulador não comprova instalação física. Uma mensagem de sucesso do instalador também não comprova os fluxos do app.
7. Para renovação, reutilize o mesmo build funcional. Confirme cadastro individual no renovador, origem do IPA e nova validade. Daemon ativo não comprova renovação; registre evento, validade estendida, mesmo build e abertura.
8. Ao falhar, confira o estado antes de repetir. Preserve o último pacote funcional e os dados. Prefira correção com build superior a downgrade de banco incompatível. Pare diante de identidade divergente, custo não coberto ou necessidade de exclusão de dados e exponha a decisão necessária.

## Autorizações e evidência

Aplique a autorização já concedida sem pedir a mesma confirmação novamente. Criar código não autoriza publicar, enviar código a CI, gastar, instalar/remover apps ou alterar contas. Credenciais e segundo fator são preenchidos pela pessoa nos fluxos oficiais, nunca em chats, exemplos ou logs.

Relate separadamente código/testes, compilação, validação do IPA, instalação física e renovação. Marque o que foi executado, ficou pendente ou não se aplica. Não prometa operação contínua, custo zero garantido ou recursos que a conta não oferece. Consulte os links oficiais nas referências quando limites ou requisitos puderem ter mudado.
