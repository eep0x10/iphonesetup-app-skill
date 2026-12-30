# Compilar e gerar um IPA

IPA é o pacote do aplicativo para instalação no iPhone. Ele contém uma pasta `Payload` e, dentro dela, o app. A assinatura e o perfil de provisionamento autorizam o app a executar no aparelho. O exemplo abaixo gera um pacote **sem assinatura**, destinado à assinatura local posterior no Sideloadly; não é uma exportação para App Store/TestFlight.

## Preparar o projeto

Confira o projeto, a revisão e o ambiente antes de compilar. Mantenha um Bundle ID estável e exclusivo, como o exemplo fictício `com.example.meuapp`, substituído pelo identificador real do projeto. Registre a versão mínima do iOS e as extensões. Confira as capabilities disponíveis para a conta antes de depender de iCloud, grupos ou notificações.

Nos projetos com geradores ou frameworks, execute primeiro o procedimento existente: por exemplo, geração do projeto, resolução de dependências e instalação de pods quando realmente usados. Os exemplos não substituem essas etapas e não criam um projeto Xcode.

No Xcode, em Product → Scheme → Manage Schemes, compartilhe o esquema que será usado no CI. Confira se os arquivos correspondentes estão no controle de versão. Use o nome exato listado pelo Xcode.

## Mac com Xcode

Instale o Xcode completo por um canal oficial da Apple, abra-o e conclua a configuração inicial. Apenas o pacote Command Line Tools não contém o SDK completo do iOS. No Terminal, a partir da pasta do app:

```bash
xcode-select --print-path
xcodebuild -version
xcodebuild -list -project "MeuApp.xcodeproj"
```

Se o projeto usa workspace, use `-workspace "MeuApp.xcworkspace"` no lugar de `-project`. Confira a [referência de linha de comando da Apple](https://developer.apple.com/library/archive/technotes/tn2339/_index.html) e o `xcodebuild -help` do Xcode instalado: a nota técnica é arquivada, e opções de exportação podem mudar.

Execute os testes já existentes. Este é um exemplo para um esquema que contém testes, escolhendo o **UDID de um simulador disponível**, listado pelo primeiro comando:

```bash
xcrun simctl list devices available
xcodebuild test -project "MeuApp.xcodeproj" -scheme "MeuApp" \
  -destination "platform=iOS Simulator,id=UDID_DO_SIMULADOR"
```

Substitua o destino; não use o texto `UDID_DO_SIMULADOR` literalmente. A ausência de testes no esquema exige outro plano de verificação, não uma alegação de testes aprovados.

## Gerar IPA para assinar no Sideloadly

Copie [build-unsigned.sh](../assets/build-unsigned.sh) para `scripts/ios/build-unsigned.sh` no projeto do app. Ele aceita projeto ou workspace, esquema e uma pasta de saída. Exemplo no Terminal do Mac:

```bash
bash scripts/ios/build-unsigned.sh "MeuApp.xcodeproj" "MeuApp" "dist/ios-build-1"
```

O script compila `Release` para dispositivo com assinatura desativada, exige um único `.app` no produto principal, cria `App.ipa` e calcula `App.ipa.sha256`. Não sobrescreve esses arquivos se já existirem. Em projetos com vários produtos, configurações próprias ou capabilities especiais, adapte o empacotamento ao método real do app.

Antes de entregar, copie o [inspetor](../scripts/inspect_ipa.py) para `scripts/ios/inspect_ipa.py` e execute:

```bash
python3 scripts/ios/inspect_ipa.py "dist/ios-build-1/App.ipa" \
  --sha256-file "dist/ios-build-1/App.ipa.sha256"
```

Ele confere a estrutura e os metadados para iPhoneOS e lista extensões; não verifica assinatura, entitlements ou integridade funcional do binário. Compare manualmente as extensões listadas com as exigidas pelo app. Inspecione configurações de servidor e migrações no projeto. Preserve o último pacote funcional em local privado.

## GitHub Actions privado: opcional

Use apenas se houver autorização para enviar o código ao GitHub. No painel **Billing**, confira a franquia restante, o preço do runner macOS e o armazenamento. O consumo incluído pode ser apresentado em valor monetário; não presuma um número fixo de minutos gratuitos. [Cobrança oficial](https://docs.github.com/en/billing/concepts/product-billing/github-actions).

Configure o orçamento e, quando disponível, a opção **Stop usage when budget limit is reached** para bloquear excedentes. Um alerta sozinho não interrompe cobrança. Confirme no painel o controle efetivo para o seu plano. Se não puder confirmar cobertura e bloqueio adequados, use o Mac local ou aguarde a reposição da franquia. [Guia oficial de orçamentos](https://docs.github.com/en/billing/how-tos/set-up-budgets).

1. No repositório **privado do app**, copie o script e o inspetor para `scripts/ios/`, como acima.
2. Adapte [ios-unsigned.yml](../assets/ios-unsigned.yml) e salve-o como `.github/workflows/ios-unsigned.yml`. Ele exige repositório privado, confirmação de custo e disparo manual. O workflow precisa existir na branch padrão para aparecer no disparo manual.
3. Configure `project` e `scheme` no disparo. Prepare as dependências próprias do projeto antes do passo de build. Acrescente os testes reais do app, já validados no ambiente correspondente.
4. Confira a imagem macOS, o Xcode e as versões das actions antes de adotar o exemplo. O workflow registra o Xcode disponível e usa `macos-15`, um rótulo específico que também pode receber atualizações. Consulte as [imagens oficiais](https://github.com/actions/runner-images). Quando o projeto exigir uma versão exata do Xcode, selecione uma instalação existente no runner com `DEVELOPER_DIR` e valide `xcodebuild -version`.
5. Em Actions → iOS unsigned → Run workflow, selecione a branch/revisão desejada. Inicie uma única execução. Confira conclusão e commit antes de baixar o artefato `ios-unsigned-<commit>`.

O exemplo usa permissões de leitura, duração máxima de 20 minutos, retenção de um dia e cancelamento de execução anterior da mesma branch. Não usa secrets Apple. Tempo e retenção reduzem consumo; não substituem o controle financeiro da conta. Guarde o IPA em armazenamento privado antes de o artefato expirar. [Artefatos no GitHub Actions](https://docs.github.com/en/actions/tutorials/store-and-share-data).

As actions seguem as versões principais verificadas nos repositórios oficiais de [checkout](https://github.com/actions/checkout) e [upload-artifact](https://github.com/actions/upload-artifact). Para maior reprodutibilidade, fixe o SHA completo da versão revisada e mantenha-o atualizado. Não copie um SHA sem conferir a origem.

## Conferir no Windows

Baixe o artefato da execução correta, extraia o ZIP externo do GitHub e mantenha `App.ipa` intacto. O inspetor usa o hash no início da linha do arquivo gerado por `shasum`:

```powershell
python scripts/ios/inspect_ipa.py "entrega/App.ipa" --sha256-file "entrega/App.ipa.sha256"
```

Um checksum confirma igualdade com o arquivo de referência, não a confiabilidade da origem. Se o hash não bater ou a revisão não for a esperada, pare e recupere o pacote da origem correta.

## Quando usar arquivo assinado do Xcode

Se o projeto já usa assinatura e exportação pelo Xcode, mantenha esse fluxo. `archive` e `-exportArchive` exigem configuração de assinatura, perfil, método de exportação e capabilities compatíveis com a conta. Use Organizer ou as opções aceitas pelo `xcodebuild -help` instalado. Não trate o IPA sem assinatura deste exemplo como arquivo pronto para instalação direta ou publicação.
