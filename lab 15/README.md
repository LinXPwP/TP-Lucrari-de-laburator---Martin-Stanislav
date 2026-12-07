# Laboratorul 15 – Martin Stanislav, SI-262

Proiect local de sinteză. Reutilizează codul disponibil din laboratoarele 12 și 13, cu extensia GIF și orchestratorul de misiune. Modulele privesc, aparare, windows și recon au fost reconstruite pentru această demonstrație (nu sunt copii confirmate ale surselor din depozitul studentului). Nu suprascrie automat modulele personale: compară și integrează modificările necesare. Regulile de detecție sunt euristici didactice limitate, nu evaluări complete.

Rulează comenzile din raport_misiune.md din rădăcina proiectului. Pentru teste: `python -m pip install pytest`, apoi `python -m pytest -q arsenal`.

Datele din start_S15.zip au rămas identice. Lipsește jurnal.pdf, deci sunt 4 probe, nu 5. DNS live nu a putut fi verificat în mediul de execuție. Testul recon folosește monkeypatch. Proba PDF demonstrativă din laboratorul 13 rămâne exclusiv în folderul forensics/probe, nu în misiunea 15.

Predare în depozitul personal, după integrarea și verificarea codului:
```
git status
git add arsenal raport_misiune.json raport_misiune.md
git commit -m "sinteza: misiune rulata, raport si constatari"
git push
git rev-list --count HEAD
git log --oneline
```
Nu s-a creat un istoric Git artificial și nu s-a efectuat push.
