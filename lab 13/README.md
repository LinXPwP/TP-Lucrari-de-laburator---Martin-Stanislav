# Laboratorul 13 – Martin Stanislav, SI-262

Copiați `arsenal/forensics` și `reparare` în depozitul de curs. Nu suprascrieți fișierele din laboratoarele anterioare. Fișierele __init__.py goale sunt incluse pentru pachete.

## Atenție: probă lipsă
Arhiva originală start_S13.zip conține numai trei probe în fiecare folder. Lipsește raport.pdf. Pentru verificare locală, am adăugat în ambele foldere același PDF demonstrativ, cu SHA-256 trunchiat e626f5db5f2e5356 (nu este proba profesorului, a cărei amprentă așteptată este 9023842e09242e5d). Celelalte probe și testele originale din reparare au rămas identice octet cu octet. Înlocuiți PDF-ul demonstrativ cu cel oficial când îl primiți. Fără această completare, testul de scanare eșuează în ambele lucrări.

## Rulare (din rădăcina depozitului)
```powershell
python -m pip install pytest
python -m arsenal.forensics.amprente arsenal/forensics/probe
python -m pytest -q arsenal/forensics/test_amprente.py
cd reparare
python -m pytest -q
cd ..
```
Ambele suite au 3 passed cu PDF-ul demonstrativ. `rezultate_teste.txt` conține rulările reale înainte și după corectări. Nu modificați testele pentru a ascunde probele lipsă.

## Predare
După verificarea probelor oficiale:
```powershell
git add arsenal/forensics reparare
git commit -m "forensics: tip + amprenta cu with si teste; reparare suita"
git push
```
