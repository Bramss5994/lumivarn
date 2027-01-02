Unicode true
SetCompressor /SOLID lzma
!include MUI2.nsh
!include x64.nsh
Name "Lumivarn"
OutFile "${SORTIE}"
InstallDir "$LOCALAPPDATA\Programs\Lumivarn"
InstallDirRegKey HKCU "Software\Lumivarn" "Dossier"
RequestExecutionLevel user
BrandingText "Lumivarn, accès anticipé"
!define MUI_ICON "lumivarn.ico"
!define MUI_UNICON "lumivarn.ico"
!define MUI_ABORTWARNING
!define MUI_FINISHPAGE_RUN "$INSTDIR\Lumivarn.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Lancer Lumivarn"
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "French"
!define CLE "Software\Microsoft\Windows\CurrentVersion\Uninstall\Lumivarn"
!macro FERME un
Function ${un}ferme
  essai:
  System::Call 'kernel32::OpenMutexW(i 0x100000, i 0, w "Lumivarn-jeu") p .r0'
  StrCmp $0 0 libre
  System::Call 'kernel32::CloseHandle(p r0)'
  MessageBox MB_RETRYCANCEL|MB_ICONEXCLAMATION "Lumivarn est ouvert. Ferme le jeu, puis clique sur Réessayer." /SD IDCANCEL IDRETRY essai
  Abort
  libre:
FunctionEnd
!macroend
!insertmacro FERME ""
!insertmacro FERME "un."
Function .onInit
  ${IfNot} ${RunningX64}
    MessageBox MB_OK "Lumivarn demande un Windows 64 bits." /SD IDOK
    Abort
  ${EndIf}
  Call ferme
FunctionEnd
Function un.onInit
  Call un.ferme
FunctionEnd
Section
  SetOutPath "$INSTDIR"
  File "${BUILD}\Lumivarn.exe"
  File "lumivarn.ico"
  SetOutPath "$INSTDIR\moteur"
  File "${BUILD}\node.exe"
  Delete "$INSTDIR\moteur\cloudflared.exe"
  RMDir /r "$INSTDIR\jeu\${VERSION}"
  SetOutPath "$INSTDIR\jeu\${VERSION}"
  File /r "${BUILD}\jeu\*.*"
  Delete "$INSTDIR\rejet.txt"
  Delete "$INSTDIR\precedent.txt"
  FileOpen $0 "$INSTDIR\actuel.txt" w
  FileWrite $0 "${VERSION}"
  FileClose $0
  SetOutPath "$INSTDIR"
  WriteUninstaller "$INSTDIR\Desinstaller.exe"
  CreateShortCut "$SMPROGRAMS\Lumivarn.lnk" "$INSTDIR\Lumivarn.exe" "" "$INSTDIR\lumivarn.ico"
  CreateShortCut "$DESKTOP\Lumivarn.lnk" "$INSTDIR\Lumivarn.exe" "" "$INSTDIR\lumivarn.ico"
  WriteRegStr HKCU "Software\Lumivarn" "Dossier" "$INSTDIR"
  WriteRegStr HKCU "${CLE}" "DisplayName" "Lumivarn"
  WriteRegStr HKCU "${CLE}" "DisplayVersion" "Accès anticipé"
  WriteRegStr HKCU "${CLE}" "DisplayIcon" "$INSTDIR\lumivarn.ico"
  WriteRegStr HKCU "${CLE}" "UninstallString" '"$INSTDIR\Desinstaller.exe"'
  WriteRegStr HKCU "${CLE}" "QuietUninstallString" '"$INSTDIR\Desinstaller.exe" /S'
  WriteRegDWORD HKCU "${CLE}" "NoModify" 1
  WriteRegDWORD HKCU "${CLE}" "NoRepair" 1
SectionEnd
Section "Uninstall"
  RMDir /r "$INSTDIR\jeu"
  RMDir /r "$INSTDIR\moteur"
  Delete "$INSTDIR\Lumivarn.exe"
  Delete "$INSTDIR\lumivarn.ico"
  Delete "$INSTDIR\actuel.txt"
  Delete "$INSTDIR\precedent.txt"
  Delete "$INSTDIR\rejet.txt"
  Delete "$INSTDIR\Desinstaller.exe"
  RMDir "$INSTDIR"
  Delete "$SMPROGRAMS\Lumivarn.lnk"
  Delete "$DESKTOP\Lumivarn.lnk"
  DeleteRegKey HKCU "${CLE}"
  DeleteRegKey HKCU "Software\Lumivarn"
  MessageBox MB_YESNO|MB_DEFBUTTON2 "Effacer aussi tes sauvegardes ? Réponds Non pour les garder." /SD IDNO IDNO fin
  RMDir /r "$LOCALAPPDATA\Lumivarn"
  fin:
SectionEnd
