# Project Launcher Tray (Python)

MVP para Windows que roda na bandeja do sistema e abre projetos na IDE padrão.

## Funcionalidades MVP

- Configuração inicial: pasta padrão de projetos + IDE padrão.
- Lista de projetos de primeiro nível (subpastas diretas).
- Abertura do projeto selecionado na IDE padrão.
- Permanece na bandeja após abrir projeto.
- Configurações reabríveis pelo menu da bandeja.
- Opção de iniciar com o Windows.

## Download

Baixe o `ProjectLauncherTray-Setup.exe` na [página de releases](https://github.com/codeIsrael/project-launcher-tray/releases/latest).

O instalador não tem assinatura digital, então o Windows SmartScreen pode exibir um aviso. Para conferir o arquivo, compare o hash dele com o `SHA256SUMS.txt` da release.

## Requisitos

- Windows
- Python 3.11+

## Instalação

```bash
pip install -r requirements.txt
```

## Execução

```bash
python -m app.main
```

## Empacotar em EXE

```bash
pip install pyinstaller
pyinstaller --noconfirm pyinstaller.spec
```

O arquivo final ficará em `dist/ProjectLauncherTray.exe`.

## Publicar uma nova versão

Crie e envie uma tag no formato `vX.Y.Z`. O GitHub Actions gera o executável e o instalador e publica a release:

```bash
git tag v0.2.0
git push origin v0.2.0
```

Para testar o build sem publicar, execute o workflow **Release** manualmente na aba Actions.

## Ícone customizado (opcional)

- Coloque o arquivo `icon.ico` em `app/resources/icon.ico`.
- O app usa esse ícone na bandeja e no executável empacotado.
- Se o arquivo não existir, o app usa um ícone padrão do sistema.
