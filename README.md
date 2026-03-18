# Project Launcher Tray (Python)

MVP para Windows que roda na bandeja do sistema e abre projetos na IDE padrão.

## Funcionalidades MVP

- Configuração inicial: pasta padrão de projetos + IDE padrão.
- Lista de projetos de primeiro nível (subpastas diretas).
- Abertura do projeto selecionado na IDE padrão.
- Permanece na bandeja após abrir projeto.
- Configurações reabríveis pelo menu da bandeja.
- Opção de iniciar com o Windows.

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

## Ícone customizado (opcional)

- Coloque o arquivo `icon.ico` em `app/resources/icon.ico`.
- O app usa esse ícone na bandeja e no executável empacotado.
- Se o arquivo não existir, o app usa um ícone padrão do sistema.
