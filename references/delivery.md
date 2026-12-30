# Instalar, atualizar e renovar

Escolha o método já usado no app e preserve sua identidade. Para uma conta gratuita, consulte os limites de Personal Team da [Apple](https://developer.apple.com/help/account/basics/about-your-developer-account): há restrições de apps, App IDs e aparelhos; os perfis pessoais expiram em sete dias. Extensões e capabilities precisam ser avaliadas individualmente.

## Primeira instalação pelo Windows

1. Baixe o Sideloadly somente de [sideloadly.io](https://sideloadly.io/). Confira os requisitos atuais do Windows e dos componentes Apple nesse site. A documentação do Sideloadly exige versões web de iTunes/iCloud em seu fluxo Windows; não misture variantes incompatíveis nem remova software existente sem avaliar o impacto e a autorização.
2. Conecte o iPhone por USB, desbloqueie-o e conclua a confiança no computador, conforme a [Apple](https://support.apple.com/en-us/109054). Confirme que é o aparelho pretendido.
3. Abra o Sideloadly e selecione o IPA verificado, o aparelho e a Conta Apple pretendida. A própria pessoa fornece credenciais e segundo fator no aplicativo. Revise as opções de identificador e extensões; não ative alterações automáticas sem avaliar o efeito.
4. Inicie a instalação. Se o iOS solicitar confiança no desenvolvedor ou Modo de Desenvolvedor, siga as instruções no aparelho. O [guia oficial de Modo de Desenvolvedor](https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device) explica ativação e reinicialização. O caminho do ajuste pode variar conforme o iOS.
5. Abra o app no iPhone e teste o fluxo principal. Confira versão/build, persistência de dados após fechar e abrir e cada widget/extensão esperado. Registre o resultado.

O Sideloadly informa suporte a renovação automática e instalação pela rede local. A descoberta por Wi-Fi exige pareamento prévio por USB e pode depender do Bonjour no Windows. Confira as [perguntas frequentes do projeto](https://sideloadly.io/faq). Valide a descoberta sem cabo antes de depender de renovação sem fio. O acesso a um servidor por VPN não prova que o instalador consegue descobrir o iPhone.

## Atualizar sem perder dados

Antes de instalar, guarde um backup ou exportação compatível dos dados quando o app oferecer esse recurso. Preserve o último IPA funcional. Verifique a conta/equipe e o **Bundle ID efetivo após a assinatura**, que pode diferir do código-fonte. Mantenha também identificadores de extensões e grupos. Trocar identidade pode criar outro app ou interromper acesso a dados compartilhados e Keychain.

Produza um novo build superior, teste migrações e confira o IPA. Se houver serviço remoto, disponibilize antes uma API compatível com o cliente antigo e com o novo. Instale sobre a versão existente pelo mesmo método. Não desinstale como tentativa inicial de resolver erro de assinatura.

Depois, confira no aparelho:

- Versão e build esperados, abertura e fluxo principal.
- Dados anteriores, inclusive após reiniciar o app.
- Sincronização em ambas as direções, quando existir, usando dados de teste que possam ser removidos.
- Widgets/extensões, inclusive interações que dependam do app.
- Renovação cadastrada para este app e apontando para o novo pacote.

Um pacote que compila ou instala pode ainda ter problemas de migração. Se houver falha, preserve os dados e prefira um build corretivo superior. Um downgrade pode ser incompatível com um banco já migrado.

## Renovar a assinatura

Renovação é reassinar o **mesmo build**, mantendo a identidade. No Sideloadly, normalmente não exige recompilar o projeto. Reutilize o IPA funcional conhecido; não baixe pacotes de procedência incerta.

Habilite e confira a renovação automática **para cada app**, usando os controles disponíveis na versão instalada. Mantenha o computador ligado, a sessão do usuário e o daemon ativos e o iPhone pareado acessível periodicamente. Valide a rede local e siga os requisitos atuais do Sideloadly. Não presuma um horário fixo ou renovação garantida.

Para comprovar, confira o evento de renovação, a nova validade exibida pelo instalador/perfil quando disponível, o mesmo número de build e a abertura do app. Registre data e pendências em local privado. Se só o daemon estiver ativo, a renovação continua não comprovada.

Se venceu ou falhou, abra o Sideloadly, confirme aparelho/conta/IPA e reassine manualmente o mesmo build. Antes de tentar novamente, leia o erro e confira a instalação atual. Preserve a identidade e os dados; não remova outros apps ou extensões para liberar capacidade sem decisão explícita.

## Recuperação opcional do Wi-Fi no Windows

Este procedimento serve para uma estação autorizada em que o iPhone às vezes deixa de aparecer no instalador por Wi-Fi. É uma configuração opcional a implementar e validar no ambiente; esta skill não fornece nem instala um monitor pronto. Não é necessária quando a descoberta já funciona.

A Apple documenta o [reinício do Apple Mobile Device Service](https://support.apple.com/en-us/102347) como uma medida para problemas de reconhecimento no Windows. A política de automação abaixo é uma proposta conservadora deste guia, não uma recomendação oficial da Apple. O serviço é compartilhado: reiniciá-lo pode interromper conexões de outros apps na estação.

### Conferir antes de configurar

Confirme o serviço instalado, o pareamento por USB e a descoberta Wi-Fi funcional em uma situação normal. Identifique ferramentas locais confiáveis que consigam consultar o usbmux, responsável pelas conexões com o dispositivo, e o Bonjour, que anuncia serviços na rede local. Não instale dependências nem copie registros de pareamento como parte de uma simples leitura desta documentação.

A consulta usbmux precisa incluir dispositivos de rede; uma lista filtrada só para USB não serve. Use os mecanismos de correlação suportados pelas ferramentas para reconhecer, em registro privado, **um único iPhone pareado** no anúncio `_apple-mobdev2._tcp` do Bonjour. Um anúncio qualquer, um nome parecido ou apenas um endereço IP não comprovam essa identidade. Se não conseguir reconhecer o aparelho sem ambiguidade, não habilite reinício automático. A [documentação oficial de Bonjour](https://developer.apple.com/bonjour/) explica a descoberta; o formato e a correlação de mobdev2 devem ser verificados nas ferramentas efetivamente disponíveis.

### Definir as condições

| Controle | Comportamento exigido |
|---|---|
| Frequência | Uma checagem a cada **5 minutos**, sem execuções sobrepostas e com tempo máximo por sondagem. |
| Falha confirmada | Consulta usbmux concluída com sucesso e lista vazia, enquanto Bonjour mobdev2 reconhece o único iPhone pareado. Exigir a combinação em **duas checagens consecutivas**, separadas pelo intervalo normal. |
| Sem evidência suficiente | Erro, timeout, ausência do anúncio, identidade ambígua ou mais de um aparelho pareado impedem a ação e zeram a contagem. Retorno saudável também zera a contagem. |
| Operação em andamento | Pausar durante instalação, assinatura, renovação, sincronização, backup ou transferência. A pausa zera a contagem. Use bloqueio compartilhado com os fluxos que operam no aparelho; se a atividade não puder ser determinada com segurança, mantenha a pausa ou o modo de observação. |
| Limite de reinícios | No máximo uma tentativa em **6 horas**, contadas antes de iniciar a ação, inclusive se falhar. Persistir o bloqueio entre execuções e reinicializações; estado ausente ou inconsistente impede nova tentativa até revisão. |
| Nova tentativa | Somente após o prazo e duas novas ocorrências consecutivas. Não repetir em laço nem acumular reinícios pendentes. |

Mesmo com todos os sinais, o problema do serviço continua sendo uma hipótese. Não reinicie o computador, Bonjour ou outros serviços como efeito colateral; não exclua pareamentos e não altere o cadastro de renovação.

### Separar observação e ação administrativa

Configure uma tarefa agendada **sem elevação**, no contexto do usuário adequado ao instalador, para observar a cada cinco minutos. Limite sua duração, impeça sobreposição e mantenha logs privados curtos com resultado, motivo da decisão e horário, sem credenciais ou identificadores completos. O Agendador oferece [repetição por intervalo](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-repetitiontype-complextype).

Prepare separadamente, com a autorização administrativa pertinente, uma ação sob demanda que só possa reiniciar o **Apple Mobile Device Service** local. Fixe o executável e o comando com o nome exato do serviço confirmado na estação: não aceite nome de serviço, caminho, script ou argumentos fornecidos pelo monitor. Não use curingas ou ação genérica de execução administrativa.

Proteja a definição da ação, seu código e o estado do bloqueio contra escrita por usuários sem privilégio. Se delegar à tarefa limitada o direito de disparar a ação, conceda somente o necessário para execução, sem permitir alterá-la. A parte privilegiada deve impor o bloqueio de seis horas e revalidar a pausa antes de agir; um pedido do monitor não pode ignorar essas condições. Confira a documentação da Microsoft sobre [contextos e permissões de tarefas](https://learn.microsoft.com/en-us/windows/win32/taskschd/security-contexts-for-running-tasks) e [Restart-Service](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/restart-service). Se a separação não puder ser comprovada, mantenha somente a observação.

### Validar, conferir e desfazer

Teste primeiro em modo de observação, sem reiniciar serviços. Exercite resultado saudável, primeira e segunda ocorrência, erro de consulta, ausência de Bonjour, múltiplos aparelhos, pausa e bloqueio após tentativa falha. Confirme que o usuário limitado não pode modificar a ação administrativa e que a pausa impede interferência em uma operação real. Não gere uma falha interrompendo uma instalação ou renovação.

Depois de uma tentativa autorizada em período ocioso, confira se o serviço voltou a executar e repita a consulta usbmux e a descoberta no instalador, dentro de uma janela curta e limitada. Registre recuperação confirmada ou falha pendente. **Não force renovação** para testar o reinício: dispositivo descoberto não comprova assinatura renovada. A renovação continua a cargo do método já configurado, com verificação própria de validade e abertura do app.

Documente como pausar e desativar a tarefa de observação, impedir novos disparos e remover somente os componentes criados para essa recuperação. Preserve o serviço Apple, o pareamento, os dados e o renovador existentes. Não prometa disponibilidade contínua; se a recuperação não resolver, mantenha o bloqueio e investigue manualmente.

## Alternativa: executar pelo Xcode no Mac

Para quem tem um Mac, Xcode oferece o fluxo oficial de teste no aparelho. Abra o projeto ou workspace correto, adicione a Conta Apple em Settings → Apple Accounts e configure a equipe em Signing & Capabilities. Use assinatura automática quando adequada ao projeto e mantenha o Bundle ID exclusivo.

Conecte e pareie o iPhone, selecione-o como destino e execute Product → Run. Conclua no aparelho os passos solicitados e teste o app. Veja o [procedimento oficial da Apple](https://developer.apple.com/documentation/xcode/running-your-app-on-simulated-or-physical-devices).

Em Personal Team, será necessário provisionar novamente periodicamente; o caminho do Xcode pode recompilar e reinstalar ao executar Run. Ele não usa o daemon do Sideloadly. Antes de alternar entre Xcode e Sideloadly em um app já instalado, compare a identidade de assinatura e proteja os dados. Não suponha que dois métodos com o mesmo nome visível sejam intercambiáveis.

## Resolver problemas sem apagar dados

| Sintoma | Primeira verificação |
|---|---|
| iPhone não aparece | Cabo, confiança, desbloqueio, componentes Apple compatíveis e pareamento; teste USB antes do Wi-Fi. |
| Aparece por USB, mas não por Wi-Fi | Mesma rede local, descoberta/Bonjour e configuração de sincronização; confira isolamento de clientes na rede. |
| Limite de apps ou App IDs | Uso atual da conta e requisitos de extensões; aguarde a capacidade ou escolha uma alternativa autorizada. |
| Erro de assinatura na atualização | Conta/equipe, identificador efetivo, capabilities e detalhes do log. Preserve a instalação. |
| Instalou, mas não abre | Validade, confiança/Modo de Desenvolvedor, iOS mínimo e log de falha do app. |
| Dados ausentes após atualização | Identidade e migração; não apague nem substitua backups antes de diagnosticar. |
| Renovação não ocorreu | Cadastro individual, pacote de origem, validade, daemon, sessão, rede, autenticação e limites. |

Compartilhe apenas o trecho necessário do erro, removendo contas, identificadores do aparelho, endereços internos e tokens. Diferencie o que foi observado no aparelho do que é uma hipótese.
