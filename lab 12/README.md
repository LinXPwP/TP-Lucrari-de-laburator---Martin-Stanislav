# Laboratorul 12 – Martin Stanislav, SI-262

Deschide rădăcina depozitului în VS Code și copiază folderul `arsenal` și fișierul `proba.py` fără a șterge lucrările precedente. Rulează comenzile din rădăcină.

```powershell
python -m pip install pytest
python -m arsenal.unelte.amprenta
python -m arsenal.unelte.codare
python proba.py
python -m arsenal.orchestrator U2FsdXQ=
python -m arsenal.orchestrator example.com
python -m pytest -q arsenal/unelte/test_unelte.py
```

A1: comanda `python -c "from arsenal.unelte.baza import Unealta; Unealta('x').ruleaza()"` trebuie să producă intenționat NotImplementedError.

B2: versiunea finală include și Lungime (B3), de aceea afișează trei rezultate.

Predare din depozitul propriu:
```powershell
git add arsenal proba.py
git commit -m "arsenal: clasa de baza Unealta, subclase, orchestrator"
git push
```
