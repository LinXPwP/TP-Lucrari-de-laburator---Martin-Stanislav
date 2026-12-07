# Raport de evaluare – misiunea 15

## Rezumat
Trei categorii de constatări prioritare: permisiuni Linux riscante, tentative repetate de autentificare SSH și procese Windows suspecte. Analiza este offline, pe capturile didactice furnizate.

## Constatări
- Linux: 6 căi SUID distincte; `/usr/bin/python3` și `/usr/bin/awk` sunt marcate cu risc mare. O regulă sudo NOPASSWD pentru dev necesită revizuire. Două intrări cron, fără alerte după regula simplificată utilizată. Recomandare: auditarea permisiunilor și aplicarea privilegiului minim.
- SSH: 13 eșecuri, dintre care 12 de la 198.51.100.23 (prag 10), unul de la 203.0.113.77. Indiciu de brute force, nu dovadă de acces reușit. Recomandare: investigarea autentificărilor și limitarea încercărilor.
- Windows: 5 procese, 2 suspecte: python.exe (PID 2810) în Temp și winlogon.exe (PID 3990) în Roaming. Din 6 evenimente, 4 au nivel warning/critical, inclusiv 1102 (jurnal șters) și 7045 (serviciu instalat). Recomandare: verificarea provenienței, semnăturilor și jurnalelor. Aceste indicii nu confirmă singure compromiterea.
- Forensics: 4 probe disponibile, PNG, ZIP, GIF și text fără semnătură recunoscută. Amprentele SHA-256 sunt afișate trunchiat la 16 caractere. Fișierul jurnal.pdf lipsește din arhiva originală; nu a fost substituit. Identificarea după magic bytes nu validează integral formatul.
- Recon: rezolvarea DNS pentru example.com a fost încercată, dar mediul local nu a permis rezolvarea numelui. Se repetă pe calculatorul studentului. Implementarea de rezervă verifică adresele A/AAAA prin resolverul sistemului.

## Dovezi
- `raport_misiune.json`, `enum.json`, datele originale din `arsenal/misiune/`.
- `python -m arsenal.privesc.enum arsenal/misiune`
- `python -m arsenal.aparare.detector arsenal/misiune/auth.log`
- `python -m arsenal.windows.inventar arsenal/misiune`
- `python -m arsenal.forensics.amprente arsenal/misiune/probe`
- `python -m arsenal.recon example.com --json`
- `python -m arsenal.orchestrator arsenal/misiune`
- `python -m pytest -q arsenal` – 14 teste trecute în proiectul local (testul DNS folosește un răspuns simulat).

Git: proiectul local nu conține istoricul semestrului. Commit-ul, push-ul și verificarea istoricului trebuie efectuate în depozitul studentului.
