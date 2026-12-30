# Project Launcher Tray

Abra qualquer projeto na sua IDE em poucos cliques, direto da bandeja do Windows.

O Project Launcher Tray fica ao lado do relógio e lista as pastas de projeto que você já tem. Basta clicar no ícone, escolher o projeto e ele abre na IDE, sem navegar pelo Explorador de Arquivos.

### [⬇ Baixar o instalador para Windows](https://github.com/codeIsrael/project-launcher-tray/releases/latest/download/ProjectLauncherTray-Setup.exe)

Não é preciso ter Python instalado. Versões anteriores e notas de cada versão estão na [página de releases](https://github.com/codeIsrael/project-launcher-tray/releases).

## Recursos

- **Lista automática:** mostra todas as subpastas da sua pasta de projetos.
- **Busca:** filtra por nome ou por tipo de projeto.
- **Favoritos:** use Ctrl+clique para marcar um projeto com ★ e mantê-lo no topo.
- **Novo projeto:** cria a pasta e já a deixa selecionada para abrir.
- **Tipo de projeto:** identifica Salesforce, Python, Node, Java e .NET, com um ícone para cada um.
- **Sua IDE:** detecta o VS Code automaticamente e aceita outras IDEs pelo executável.
- **Início com o Windows:** opcional, pode ser desligado nas configurações.

## Como usar

1. Instale e abra o aplicativo.
2. Na primeira execução, escolha a pasta onde ficam seus projetos e a IDE padrão.
3. Clique no ícone da bandeja e dê um duplo clique no projeto que quer abrir.

Para mudar a pasta ou a IDE depois, clique com o botão direito no ícone e escolha **Configurações**.

## Aviso do Windows na instalação

O instalador não tem assinatura digital, então o SmartScreen pode exibir um aviso. Para confirmar que o arquivo é o original, compare o hash dele com o `SHA256SUMS.txt` da [release](https://github.com/codeIsrael/project-launcher-tray/releases/latest):

```powershell
Get-FileHash .\ProjectLauncherTray-Setup.exe
```

## Privacidade

O aplicativo não acessa a internet nem coleta dados. As configurações ficam no seu computador, em `%APPDATA%\ProjectLauncher\config.json`.

## Desenvolvimento

Requer Windows e Python 3.11 ou superior. A interface usa PySide6 (Qt).

```bash
pip install -r requirements.txt
python -m app.main
```

Para gerar o executável em `dist/ProjectLauncherTray.exe`:

```bash
pip install pyinstaller
pyinstaller --noconfirm pyinstaller.spec
```

Para gerar também o instalador, compile o `installer.iss` com o [Inno Setup 6](https://jrsoftware.org/isinfo.php).

### Publicar uma nova versão

Envie uma tag no formato `vX.Y.Z`. O GitHub Actions gera o executável e o instalador e publica a release:

```bash
git tag vX.Y.Z
git push origin vX.Y.Z
```

Para testar o build sem publicar, execute o workflow **Release** manualmente na aba Actions.

## Como contribuir

Encontrou um problema ou tem uma ideia? Abra uma [issue](https://github.com/codeIsrael/project-launcher-tray/issues).

Para propor uma mudança no código:

1. Faça um fork do repositório e crie uma branch.
2. Altere o código e teste com `python -m app.main`.
3. Abra um pull request explicando o que mudou e por quê.

Para mudanças grandes, abra uma issue antes para combinar a ideia.

## Licença

Distribuído sob a [licença MIT](LICENSE).
