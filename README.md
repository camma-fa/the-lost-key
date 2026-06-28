# the-lost-key

## Descrizione

**The Lost Key** è un videogioco 2D sviluppato in **Python** utilizzando il framework **[PGZero](https://pygame-zero.readthedocs.io/en/stable/)**.

Il giocatore deve esplorare un dungeon, evitare i nemici in movimento nel labirinto, raccogliere una chiave e raggiungere la porta di uscita per completare il livello.  
Il gioco include un menu iniziale interattivo, effetti sonori e musica di sottofondo attivabili/disattivabili e animazioni dei personaggi.

## Installazione

Clonare il repository e, preferibilmente dopo aver predisposto un [virtual environment](https://pytutorial-it.readthedocs.io/it/python3.10/venv.html), installare le dipendenze

```bash
git clone https://github.com/camma-fa/the-lost-key.git
cd the-lost-key
python -m venv .venv
source .venv/bin/activate  # .\.venv\Scripts\activate su Windows
pip install -r requirements.txt
```

## Utilizzo

Aprire un terminale nella cartella del progetto ed eseguire

``` bash
pgzrun main.py
```

## Autore

Progetto realizzato da Marco Campagna utilizzando Python 3.11.9 e PGZero.
