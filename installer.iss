#define MyAppName "Project Launcher Tray"
#ifndef MyAppVersion
  #define MyAppVersion "0.2.0"
#endif
#define MyAppPublisher "Project Launcher"
#define MyAppExeName "ProjectLauncherTray.exe"

[Setup]
AppId={{5AFBBF5A-68E1-4E65-BB7A-78D6D4D5D49A}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\ProjectLauncherTray
DefaultGroupName=Project Launcher Tray
DisableProgramGroupPage=yes
OutputDir=dist
OutputBaseFilename=ProjectLauncherTray-Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern
SetupIconFile=app\resources\icon.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Tasks]
Name: "desktopicon"; Description: "Criar atalho na área de trabalho"; GroupDescription: "Atalhos:"; Flags: unchecked

[Files]
Source: "dist\ProjectLauncherTray.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Project Launcher Tray"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\Project Launcher Tray"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Executar Project Launcher Tray"; Flags: nowait postinstall skipifsilent
