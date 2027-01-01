# Essai réel sous Windows : installer, jouer, mettre à jour, fermer, désinstaller.
$ErrorActionPreference = 'Stop'; $I = "$env:LOCALAPPDATA\Programs\Lumivarn"; $D = "$env:LOCALAPPDATA\Lumivarn"
function Etat { try { (Invoke-WebRequest http://localhost:7777/maj.json -UseBasicParsing -TimeoutSec 3).Content | ConvertFrom-Json } catch { $null } }
function Attends($quoi, [scriptblock]$t, $s = 60) { for ($i = 0; $i -lt $s; $i++) { if (& $t) { Write-Host "OK : $quoi"; return }; Start-Sleep 1 }; Get-Content "$D\journal.txt" -ErrorAction SilentlyContinue; Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'node|msedge|Lumivarn' } | ForEach-Object { Write-Host $_.Name $_.CommandLine }; throw "ECHEC : $quoi" }
function Photo($n) { Add-Type -AssemblyName System.Windows.Forms, System.Drawing; $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds; $m = New-Object System.Drawing.Bitmap $b.Width, $b.Height; $g = [System.Drawing.Graphics]::FromImage($m); $g.CopyFromScreen(0, 0, 0, 0, $m.Size); $m.Save("$PWD\$n.png") }
function Fenetres { Get-CimInstance Win32_Process | Where-Object { $_.Name -in 'msedge.exe', 'chrome.exe' -and $_.CommandLine -match 'Lumivarn.fenetre' } }
Start-Process .\Lumivarn-Installation.exe /S -Wait; if (!(Test-Path "$I\Lumivarn.exe")) { throw 'installation absente' }; if (!(Test-Path "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Lumivarn.lnk")) { throw 'raccourci absent' }; Write-Host 'OK : installation'
$v = Get-Content "$I\actuel.txt"
# fausse version plus récente, servie en local
$W = "$PWD\web"; Copy-Item "$I\jeu\$v" $W -Recurse; $m = Get-Content "$W\manifeste.json" -Raw | ConvertFrom-Json; $m.version = '99.0.0'; [IO.File]::WriteAllText("$W\manifeste.json", ($m | ConvertTo-Json -Depth 5)); [IO.File]::WriteAllText("$PWD\web.cjs", "require('http').createServer((q,r)=>require('fs').readFile('web'+q.url,(e,d)=>{r.writeHead(e?404:200);r.end(d)})).listen(7901)")
$s = Start-Process "$I\moteur\node.exe" web.cjs -PassThru -WindowStyle Hidden; $env:LUMI_MAJ = 'http://127.0.0.1:7901'
$p = Start-Process "$I\Lumivarn.exe" -PassThru; Attends 'le jeu répond' { Etat }; Attends 'fenêtre ouverte' { Fenetres }; Start-Sleep 12; Photo 'windows-titre'
Invoke-WebRequest http://localhost:7777/importer -Method POST -InFile tests\essai.lumivarn -ContentType 'application/octet-stream' -Headers @{ Origin = 'http://localhost:7777' } -UseBasicParsing | Out-Null; Write-Host 'OK : sauvegarde importée'
Attends 'mise à jour prête' { (Etat).state -eq 'pret' }
Invoke-WebRequest http://localhost:7777/relancer -Method POST -Headers @{ Origin = 'http://localhost:7777' } -UseBasicParsing | Out-Null; Attends 'relancé en 99.0.0' { (Etat).version -eq '99.0.0' }
Start-Sleep 8; Photo 'windows-apres-maj'; Write-Host 'Fenêtres :' (Get-Process | Where-Object { $_.MainWindowTitle } | ForEach-Object { "$($_.Name)=$($_.MainWindowTitle)" })
Get-Process | Where-Object { $_.MainWindowTitle -match 'Lumivarn' } | ForEach-Object { $_.CloseMainWindow() | Out-Null }
Attends 'tout se ferme avec la fenêtre' { $p.HasExited -and !(Get-CimInstance Win32_Process -Filter "Name='node.exe'" | Where-Object { $_.CommandLine -match 'server\.js' }) } 30
if (!(Test-Path "$D\sauvegarde\parties\*.json")) { throw 'sauvegarde absente' }; Write-Host 'OK : sauvegarde écrite'
# version cassée : retour automatique à la précédente
Set-Content "$I\jeu\99.0.0\server.js" 'process.exit(1)'; Set-Content "$I\precedent.txt" $v -NoNewline; $p = Start-Process "$I\Lumivarn.exe" -PassThru; Attends 'retour à la version saine' { (Etat).version -eq $v }; if ((Get-Content "$I\rejet.txt") -ne '99.0.0') { throw 'rejet non noté' }
Attends 'fenêtre rouverte' { Fenetres }; Start-Sleep 6; Get-Process | Where-Object { $_.MainWindowTitle -match 'Lumivarn' } | ForEach-Object { $_.CloseMainWindow() | Out-Null }; Attends 'refermé' { $p.HasExited } 30; Stop-Process $s
Start-Process "$I\Desinstaller.exe" /S -Wait; Attends 'désinstallation, sauvegarde conservée' { !(Test-Path "$I\Lumivarn.exe") -and (Test-Path "$D\sauvegarde\parties\*.json") } 30
