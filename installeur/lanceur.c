// Lanceur de Lumivarn : démarre le jeu sans console, ouvre sa fenêtre, l'arrête proprement à la fermeture.
#ifndef UNICODE
#define UNICODE
#endif
#ifndef _UNICODE
#define _UNICODE
#endif
#define WIN32_LEAN_AND_MEAN
#include <winsock2.h>
#include <ws2tcpip.h>
#include <windows.h>
#include <shellapi.h>
#include <shlobj.h>
#include <stdio.h>
#define PORT 7777
#define N 1600
static WCHAR inst[N], data[N]; static HANDLE job;

static void msg(const WCHAR *t) { MessageBoxW(NULL, t, L"Lumivarn", MB_OK | MB_ICONINFORMATION | MB_SETFOREGROUND); }
static int lire(const WCHAR *nom, WCHAR *out, int n) { // numéro de version : chiffres et points seulement
  WCHAR p[N]; char b[64] = {0}; DWORD k = 0; out[0] = 0; _snwprintf(p, N, L"%s\\%s", inst, nom);
  HANDLE f = CreateFileW(p, GENERIC_READ, FILE_SHARE_READ, NULL, OPEN_EXISTING, 0, NULL); if (f == INVALID_HANDLE_VALUE) return 0;
  ReadFile(f, b, 30, &k, NULL); CloseHandle(f); int i = 0; for (; b[i] && i < n - 1 && ((b[i] >= '0' && b[i] <= '9') || b[i] == '.'); i++) out[i] = b[i]; out[i] = 0; return i > 0;
}
static void ecrire(const WCHAR *nom, const WCHAR *v) { WCHAR p[N]; char b[64]; DWORD k; int i = 0; for (; v[i] && i < 60; i++) b[i] = (char)v[i]; _snwprintf(p, N, L"%s\\%s", inst, nom); HANDLE f = CreateFileW(p, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, 0, NULL); if (f != INVALID_HANDLE_VALUE) { WriteFile(f, b, i, &k, NULL); CloseHandle(f); } }
static int ecoute(void) { // le serveur répond-il ?
  SOCKET s = socket(AF_INET, SOCK_STREAM, 0); struct sockaddr_in a = {0}; a.sin_family = AF_INET; a.sin_port = htons(PORT); a.sin_addr.s_addr = htonl(INADDR_LOOPBACK); int ok = connect(s, (struct sockaddr *)&a, sizeof a) == 0; closesocket(s); return ok;
}
static int app(const WCHAR *exe, WCHAR *out) { WCHAR k[300]; DWORD n = N * sizeof(WCHAR); _snwprintf(k, 300, L"SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\App Paths\\%s", exe); if (RegGetValueW(HKEY_LOCAL_MACHINE, k, NULL, RRF_RT_REG_SZ | RRF_RT_REG_EXPAND_SZ, NULL, out, &n) && (n = N * sizeof(WCHAR), RegGetValueW(HKEY_CURRENT_USER, k, NULL, RRF_RT_REG_SZ | RRF_RT_REG_EXPAND_SZ, NULL, out, &n))) return 0; if (out[0] == '"') { memmove(out, out + 1, wcslen(out) * sizeof(WCHAR)); WCHAR *q = wcschr(out, '"'); if (q) *q = 0; } return GetFileAttributesW(out) != INVALID_FILE_ATTRIBUTES; }
static HANDLE fenetre(void) { // vraie fenêtre de jeu, sans barre d'adresse
  WCHAR e[N], c[N * 3]; if (!app(L"msedge.exe", e) && !app(L"chrome.exe", e)) { ShellExecuteW(NULL, L"open", L"http://localhost:7777/", NULL, NULL, SW_SHOWNORMAL); return NULL; }
  _snwprintf(c, N * 3, L"\"%s\" --app=http://localhost:%d/ --user-data-dir=\"%s\\fenetre\" --start-maximized --no-first-run --no-default-browser-check --disable-background-mode --disable-sync --disable-features=Translate,msEdgeTranslate --autoplay-policy=no-user-gesture-required", e, PORT, data);
  STARTUPINFOW si = {sizeof si}; PROCESS_INFORMATION pi; if (!CreateProcessW(NULL, c, NULL, NULL, FALSE, 0, NULL, NULL, &si, &pi)) return NULL; CloseHandle(pi.hThread); return pi.hProcess;
}
typedef struct { DWORD pid; HWND h; } Cherche;
static BOOL CALLBACK voit(HWND h, LPARAM l) { // fenêtre visible du navigateur lancé, sinon fenêtre titrée Lumivarn si un navigateur déjà ouvert l'a prise en charge
  Cherche *c = (Cherche *)l; WCHAR k[64], t[64]; DWORD pid = 0; if (!IsWindowVisible(h)) return TRUE; GetClassNameW(h, k, 64); if (wcsncmp(k, L"Chrome_WidgetWin", 16)) return TRUE; GetWindowThreadProcessId(h, &pid); GetWindowTextW(h, t, 64);
  if (c->pid ? pid == c->pid && t[0] : !wcscmp(t, L"Lumivarn")) { c->h = h; return FALSE; } return TRUE;
}
// Attend la fin : 1 = le jeu s'est arrêté, 0 = la fenêtre est fermée. Edge peut survivre à sa fenêtre : on surveille donc la fenêtre, pas le programme.
static int attendre(HANDLE n, HANDLE win, HWND *h) {
  for (int s = 0;; s++) {
    if (WaitForSingleObject(n, 500) == WAIT_OBJECT_0) return 1; int mort = WaitForSingleObject(win, 0) == WAIT_OBJECT_0;
    if (!*h) { Cherche c = {mort ? 0 : GetProcessId(win), NULL}; EnumWindows(voit, (LPARAM)&c); *h = c.h; if (!*h && mort && s > 20) return 0; }
    else if (!IsWindow(*h)) { Sleep(1500); if (WaitForSingleObject(win, 0) != WAIT_OBJECT_0) TerminateProcess(win, 0); return 0; }
  }
}
static HANDLE jeu(const WCHAR *v, HANDLE *tuyau) { // lance le serveur ; fermer le tuyau lui demande de sauvegarder et de s'arrêter
  WCHAR c[N * 3], d[N], t[N]; SECURITY_ATTRIBUTES sa = {sizeof sa, NULL, TRUE}; HANDLE r, w, log; if (!CreatePipe(&r, &w, &sa, 0)) return NULL; SetHandleInformation(w, HANDLE_FLAG_INHERIT, 0);
  _snwprintf(t, N, L"%s\\journal.txt", data); log = CreateFileW(t, GENERIC_WRITE, FILE_SHARE_READ, &sa, CREATE_ALWAYS, 0, NULL); _snwprintf(d, N, L"%s\\jeu\\%s", inst, v); _snwprintf(c, N * 3, L"\"%s\\moteur\\node.exe\" server.js", inst);
  STARTUPINFOW si = {sizeof si}; si.dwFlags = STARTF_USESTDHANDLES; si.hStdInput = r; si.hStdOutput = si.hStdError = log; PROCESS_INFORMATION pi; BOOL ok = CreateProcessW(NULL, c, NULL, NULL, TRUE, CREATE_NO_WINDOW | CREATE_SUSPENDED, NULL, d, &si, &pi); CloseHandle(r); CloseHandle(log); if (!ok) { CloseHandle(w); return NULL; }
  AssignProcessToJobObject(job, pi.hProcess); ResumeThread(pi.hThread); CloseHandle(pi.hThread); *tuyau = w; return pi.hProcess;
}
int WINAPI wWinMain(HINSTANCE h, HINSTANCE p0, PWSTR cmd, int show) {
  WSADATA ws; WSAStartup(MAKEWORD(2, 2), &ws); GetModuleFileNameW(NULL, inst, N); *wcsrchr(inst, '\\') = 0; PWSTR la; if (SHGetKnownFolderPath(&FOLDERID_LocalAppData, 0, NULL, &la) != S_OK) return 1; _snwprintf(data, N, L"%s\\Lumivarn", la); CreateDirectoryW(data, NULL);
  CreateMutexW(NULL, FALSE, L"Lumivarn-jeu"); if (GetLastError() == ERROR_ALREADY_EXISTS) { if (ecoute()) CloseHandle(fenetre()); return 0; }
  if (ecoute()) { msg(L"Un autre programme occupe déjà la porte 7777 de ton PC, ou une ancienne version de Lumivarn est encore ouverte. Ferme-la, puis relance le jeu."); return 1; }
  WCHAR s[N]; _snwprintf(s, N, L"%s\\sauvegarde", data); SetEnvironmentVariableW(L"LUMI_DATA", s); SetEnvironmentVariableW(L"LUMI_INST", inst); _snwprintf(s, N, L"%s\\moteur\\cloudflared.exe", inst); SetEnvironmentVariableW(L"LUMI_TUNNEL", s); SetEnvironmentVariableW(L"LUMI_PARENT", L"1"); SetEnvironmentVariableW(L"NODE_OPTIONS", NULL);
  job = CreateJobObjectW(NULL, NULL); JOBOBJECT_EXTENDED_LIMIT_INFORMATION jl = {0}; jl.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE; SetInformationJobObject(job, JobObjectExtendedLimitInformation, &jl, sizeof jl);
  HANDLE win = NULL, tuyau = NULL; HWND hw = NULL; int ouverte = 0;
  for (int essai = 0; essai < 20; essai++) {
    WCHAR v[40], anc[40]; if (!lire(L"actuel.txt", v, 40)) { msg(L"L'installation est incomplète. Réinstalle Lumivarn."); return 1; }
    HANDLE n = jeu(v, &tuyau); int pret = 0; if (n) for (int i = 0; i < 300; i++) { if (WaitForSingleObject(n, 100) == WAIT_OBJECT_0) break; if (ecoute()) { pret = 1; break; } }
    if (!pret) { // version défectueuse : on revient à la précédente et on ne la reprend plus
      if (n) { TerminateProcess(n, 1); WaitForSingleObject(n, 3000); CloseHandle(n); CloseHandle(tuyau); } if (lire(L"precedent.txt", anc, 40) && wcscmp(anc, v)) { ecrire(L"rejet.txt", v); ecrire(L"actuel.txt", anc); continue; }
      msg(L"Le jeu n'a pas pu démarrer. Le détail est dans le fichier journal.txt du dossier AppData\\Local\\Lumivarn."); return 1;
    }
    if (!ouverte) { win = fenetre(); ouverte = 1; }
    if (!win) { if (WaitForSingleObject(n, 0) != WAIT_OBJECT_0) msg(L"Lumivarn est ouvert dans ton navigateur.\n\nClique sur OK quand tu as fini de jouer pour arrêter la partie."); DWORD q = 0; GetExitCodeProcess(n, &q); if (q == 42) { CloseHandle(n); CloseHandle(tuyau); continue; } }
    else { if (attendre(n, win, &hw)) { DWORD q = 0; GetExitCodeProcess(n, &q); CloseHandle(n); CloseHandle(tuyau); if (q == 42) continue; msg(L"La partie s'est arrêtée de façon inattendue. Ta sauvegarde est conservée : relance le jeu."); return 1; } }
    CloseHandle(tuyau); if (WaitForSingleObject(n, 8000) != WAIT_OBJECT_0) TerminateProcess(n, 1); return 0;
  }
  return 1;
}
