; Script Inno Setup - Gerador de Assinaturas
[Setup]
AppName=Gerador de Assinaturas
AppVersion=1.0
DefaultDirName={pf}\GeradorAssinaturas
DefaultGroupName=Gerador de Assinaturas Atualizado
UninstallDisplayIcon={app}\Gerador_assinaturas.exe
Compression=lzma
SolidCompression=yes
OutputDir=.
OutputBaseFilename=setup_gerador_assinaturas

[Files]
Source: "dist\Gerador_assinaturas.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Gerador de Assinaturas"; Filename: "{app}\gerador_assinaturas.exe"
Name: "{commondesktop}\Gerador de Assinaturas"; Filename: "{app}\gerador_assinaturas.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Criar atalho na área de trabalho"; GroupDescription: "Opções adicionais"

[Run]
Filename: "{app}\gerador_assinaturas.exe"; Description: "Executar agora"; Flags: nowait postinstall skipifsilent
