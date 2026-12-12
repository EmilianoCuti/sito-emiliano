# Linux Mint: manuale pratico per iniziare

*Una guida operativa per installare, usare e mantenere Linux Mint: requisiti, supporto USB, installazione, desktop, software, terminale, personalizzazione, backup e problemi comuni. Ogni passaggio è pensato per essere verificato, non solo letto.*

## 1. Cos'è Linux Mint e a chi serve

Linux Mint è una distribuzione desktop gratuita e open source. Si appoggia all'archivio di Ubuntu e usa lo stesso tipo di pacchetti, ma offre un desktop pensato per l'uso quotidiano: menu, pannello, gestione delle finestre e un gestore di software integrato. Non è un singolo programma: è un sistema operativo completo, con aggiornamenti, driver, strumenti di sicurezza e un repository di applicazioni.

Le tre edizioni principali differiscono per l'ambiente desktop, non per la base del sistema. La scelta dipende da gusti, schede video e quantità di RAM: su una macchina molto vecchia la differenza può essere più grande che tra due distribuzioni diverse.

| Edizione | Ambiente | Carattere | A chi si addice |
|---|---|---|---|
| Cinnamon | Desktop completo e moderno | Menu, pannello, gestione delle finestre ed effetti; buona personalizzazione | Chi vuole un sistema familiare e ricco di funzioni |
| MATE | Ambiente tradizionale | Interfaccia simile alle versioni classiche di Windows, essenziale e stabile | Chi preferisce un desktop classico e poco invasivo |
| Xfce | Leggero e personalizzabile | Pannello e finestre configurabili; minore consumo di risorse | Chi ha poca RAM o vuole controllare ogni dettaglio |

<figure class="grafico">
<p class="gt">Come scegliere l'edizione</p>
<svg viewBox="0 0 720 380" role="img" aria-label="Diagramma di scelta tra Cinnamon, MATE e Xfce in base alle esigenze di desktop, stabilità e leggerezza.">
<rect x="150" y="20" width="420" height="52" rx="6" fill="#fffdf8" stroke="#17140f" stroke-width="1.5"/>
<text x="360" y="52" text-anchor="middle" font-size="15" fill="#3a342b">Quale esperienza di desktop preferisci?</text>
<line x1="230" y1="72" x2="150" y2="120" stroke="#17140f" stroke-width="1.5"/>
<line x1="360" y1="72" x2="360" y2="120" stroke="#17140f" stroke-width="1.5"/>
<line x1="490" y1="72" x2="570" y2="120" stroke="#17140f" stroke-width="1.5"/>
<rect x="50" y="120" width="200" height="70" rx="6" fill="#17140f"/>
<text x="150" y="150" text-anchor="middle" font-size="14" fill="#fffdf8">Cinnamon</text>
<text x="150" y="172" text-anchor="middle" font-size="11" fill="#d8d0c2">completo e moderno</text>
<rect x="260" y="120" width="200" height="70" rx="6" fill="#17140f"/>
<text x="360" y="150" text-anchor="middle" font-size="14" fill="#fffdf8">MATE</text>
<text x="360" y="172" text-anchor="middle" font-size="11" fill="#d8d0c2">tradizionale</text>
<rect x="470" y="120" width="200" height="70" rx="6" fill="#17140f"/>
<text x="570" y="150" text-anchor="middle" font-size="14" fill="#fffdf8">Xfce</text>
<text x="570" y="172" text-anchor="middle" font-size="11" fill="#d8d0c2">leggero</text>
<rect x="150" y="220" width="420" height="52" rx="6" fill="#f1ebe0" stroke="#17140f" stroke-width="1.5"/>
<text x="360" y="246" text-anchor="middle" font-size="13" fill="#3a342b">Controlla RAM, disco e scheda video</text>
<text x="360" y="266" text-anchor="middle" font-size="11" fill="#6d6457">Poca memoria: Xfce. Ambiente ricco: Cinnamon.</text>
<line x1="360" y1="190" x2="360" y2="216" stroke="#17140f" stroke-width="1.5"/>
<text x="360" y="320" text-anchor="middle" font-size="12" fill="#6d6457">Se il PC è molto datato, valuta una live USB prima di installare.</text>
</svg>
</figure>

Per iniziare servono in genere almeno 2 GB di RAM, 20 GB di disco libero e un processore a 64 bit; con 4 GB di RAM e 40 GB o più il sistema ha più spazio per applicazioni e aggiornamenti. Sono indicazioni operative, non soglie assolute: un ambiente leggero può girare anche su macchine più vecchie, mentre un uso intenso con virtualizzazione chiede di più.

Linux Mint è adatto a chi vuole un sistema stabile, gratuito e con un gestore di software semplice. Meno naturale è per chi dipende da software aziendali specifici, per chi ha bisogno di certificazioni particolari o per chi non vuole gestire aggiornamenti e backup: in questi casi conviene verificare prima i requisiti e le alternative.

## 2. Preparare il supporto di installazione

Il primo passaggio è scaricare l'immagine ISO dell'edizione scelta dal sito ufficiale di Linux Mint. L'ISO è il file che contiene il sistema: non è un programma da avviare, va scritto su una chiave USB o bruciato su un supporto.

Prima di scrivere la chiave, verifica che il file sia integro. Il sito ufficiale pubblica un valore di controllo (checksum SHA-256): confronta quello del file scaricato con quello pubblicato. Se non coincidono, elimina il file e scaricalo di nuovo; un'ISO corrotta può causare errori durante l'installazione.

Su Windows il controllo si fa dal prompt dei comandi con `certutil -hashfile percorso\file.iso SHA256`; su Linux e macOS con `sha256sum percorso/file.iso` (su macOS, `shasum -a 256`). Il comando restituisce una stringa lunga: va confrontata carattere per carattere con quella pubblicata.

Per scrivere la chiave USB esistono strumenti semplici. Rufus è pensato per Windows; balenaEtcher funziona su più sistemi; da Linux si può usare `dd`, ma richiede attenzione perché scrive sul dispositivo indicato.

| Strumento | Sistema | Quando usarlo | Attenzione |
|---|---|---|---|
| Rufus | Windows | Chi vuole un'interfaccia grafica e opzioni chiare | Cancella tutti i dati della chiave |
| balenaEtcher | Windows, macOS, Linux | Chi vuole un flusso uniforme tra i sistemi | Seleziona il disco giusto: il errore è facile |
| `dd` | Linux | Chi è a proprio agio con il terminale | Scrive sul dispositivo: verifica il percorso due volte |

<figure class="grafico">
<p class="gt">Flusso di installazione</p>
<svg viewBox="0 0 720 620" role="img" aria-label="Flusso di installazione in otto tappe: scaricare l'ISO, verificare il checksum, scrivere la chiave USB, avviare dal supporto, provare la sessione live, scegliere le partizioni, installare, fare i primi aggiornamenti.">
<rect x="120" y="20" width="480" height="48" rx="6" fill="#fffdf8" stroke="#17140f" stroke-width="1.5"/>
<text x="360" y="50" text-anchor="middle" font-size="14" fill="#3a342b">1. Scarica l'ISO dell'edizione scelta</text>
<line x1="360" y1="68" x2="360" y2="92" stroke="#17140f" stroke-width="1.5"/>
<rect x="120" y="92" width="480" height="48" rx="6" fill="#fffdf8" stroke="#17140f" stroke-width="1.5"/>
<text x="360" y="122" text-anchor="middle" font-size="14" fill="#3a342b">2. Confronta il checksum SHA-256</text>
<line x1="360" y1="140" x2="360" y2="164" stroke="#17140f" stroke-width="1.5"/>
<rect x="120" y="164" width="480" height="48" rx="6" fill="#fffdf8" stroke="#17140f" stroke-width="1.5"/>
<text x="360" y="194" text-anchor="middle" font-size="14" fill="#3a342b">3. Scrivi la chiave USB</text>
<line x1="360" y1="212" x2="360" y2="236" stroke="#17140f" stroke-width="1.5"/>
<rect x="120" y="236" width="480" height="48" rx="6" fill="#fffdf8" stroke="#17140f" stroke-width="1.5"/>
<text x="360" y="266" text-anchor="middle" font-size="14" fill="#3a342b">4. Avvia dal supporto</text>
<line x1="360" y1="284" x2="360" y2="308" stroke="#17140f" stroke-width="1.5"/>
<rect x="120" y="308" width="480" height="48" rx="6" fill="#fffdf8" stroke="#17140f" stroke-width="1.5"/>
<text x="360" y="338" text-anchor="middle" font-size="14" fill="#3a342b">5. Prova la sessione live</text>
<line x1="360" y1="356" x2="360" y2="380" stroke="#17140f" stroke-width="1.5"/>
<rect x="120" y="380" width="480" height="48" rx="6" fill="#fffdf8" stroke="#17140f" stroke-width="1.5"/>
<text x="360" y="410" text-anchor="middle" font-size="14" fill="#3a342b">6. Scegli le partizioni</text>
<line x1="360" y1="428" x2="360" y2="452" stroke="#17140f" stroke-width="1.5"/>
<rect x="120" y="452" width="480" height="48" rx="6" fill="#17140f"/>
<text x="360" y="482" text-anchor="middle" font-size="14" fill="#fffdf8">7. Installa il sistema</text>
<line x1="360" y1="500" x2="360" y2="524" stroke="#17140f" stroke-width="1.5"/>
<rect x="120" y="524" width="480" height="48" rx="6" fill="#a23a24"/>
<text x="360" y="554" text-anchor="middle" font-size="14" fill="#fffdf8">8. Primi aggiornamenti e backup</text>
</svg>
</figure>

Prima di toccare il disco, fai il backup dei dati importanti su un supporto separato. L'installazione può eliminare partizioni: se il disco contiene l'unico sistema operativo o file irripetibili, il backup non è un passaggio opzionale. Copia anche i file di configurazione dei programmi che usi, se possibile.

La chiave USB va usata per l'intera installazione: non rimuoverla finché il sistema non è avviato e non hai verificato che il computer si riavvii correttamente.

## 3. Installare Linux Mint

All'avvio della chiave, il firmware chiede quale dispositivo usare. Se il computer non parte dalla USB, entra nel menu di avvio della scheda madre e seleziona il supporto; se necessario, disattiva temporaneamente Secure Boot. Non modificare impostazioni del firmware senza motivo: bastano le servizi di avvio.

La sessione live permette di provare il desktop senza installare. Controlla il touchpad, la tastiera, il video, il Wi-Fi, il suono e la stampante, se ce l'hai. Se qualcosa non funziona in live, potrebbe non funzionare dopo l'installazione: è il momento di annotare il problema.

L'installer chiede lingua, disposizione della tastiera e rete. Poi presenta le opzioni di partizionamento. La scelta più importante è qui:

| Scelta | Quando usarlo | Cosa perdi o rischi |
|---|---|---|
| Cancellare il disco e installare | PC dedicato, dati già salvati altrove | Tutte le partizioni del disco |
| Installare accanto al sistema esistente | Windows presente e da conservare, spazio libero sufficiente | Spazio ridotto; dual boot da configurare |
| Altro / partizionamento manuale | Dischi già preparati o configurazione specifica | Errore di partizionamento: backup indispensabile |

Per un primo PC, l'opzione «cancellare il disco» è la più semplice, ma va usata solo se non ci sono dati da conservare. Se il disco ha più sistemi, «installare accanto» mantiene l'alternativa, ma la dimensione delle partizioni e l'avvio multiplo vanno verificati. La modalità manuale è per chi sa creare partizioni e montaggi: chi non la conosce meglio evita di rischiare il disco.

Durante l'installazione inserisci nome del computer, nome utente e password. La password del account è quella con cui accedi; la password di amministratore serve per le operazioni che richiedono privilegi. Scegli una password lunga e unica, e annotala in un gestore password, non su un foglio attaccato al monitor.

Al termine, riavvia senza la chiave USB e verifica che il sistema parta. Alla prima avvio completa la configurazione: fuso orario, lingua, connettività, stampante e schermo. Poi apri il gestore degli aggiornamenti e installa gli aggiornamenti disponibili.

Checklist finale dell'installazione:

- Il computer parte senza la chiave USB.
- L'account utente e la password funzionano.
- Gli aggiornamenti sono stati installati.
- La rete e il Wi-Fi funzionano.
- Il video e il suono sono corretti.
- La stampante, se c'è, è riconosciuta.
- I dati di backup sono leggibili.
- Conosci come aprire il gestore software e il terminale.

## 4. La prima sessione: desktop e impostazioni

Il desktop è lo spazio di lavoro: pannello in basso o in alto, menu delle applicazioni, elenco delle finestre, icona di sistema e notifiche. In Cinnamon il menu è accessibile dall'icona in basso; in MATE il menu è più tradizionale; in Xfce il pannello è configurabile in modo più diretto. Le differenze sono rapide da capire: apri il menu, apri le impostazioni e guarda dove si trovano le funzioni quotidiane.

Le impostazioni di base coprono schermo e risoluzione, volume e uscita audio, alimentazione e spegnimento, tastiera e lingua, data e ora, printer e dispositivi. Cambia una cosa alla volta e verifica l'effetto: se il sistema si comporta in modo strano, sapere quale modifica hai fatto aiuta a tornare indietro.

Il gestore degli aggiornamenti controlla i nuovi pacchetti e li installa in modo ordinato. Gli aggiornamenti del kernel vanno applicati come gli altri, ma dopo alcuni cambiamenti è necessario riavviare. Se il sistema si blocca dopo un aggiornamento, riavvia e controlla gli errori prima di assumere il peggio.

Il gestore dei driver propone driver proprietari per schede video o Wi-Fi quando il hardware li richiede. Installarli può risolvere problemi di prestazioni o compatibilità, ma le versioni sperimentali vanno evitate se una versione stabile è disponibile. Se il display si blocca dopo un cambio di driver, torna alla versione precedente tramite il gestore o la modalità di ripristino.

Il firewall blocca connessioni in ingresso non attese. Su un desktop collegato a una rete domestica o pubblica, attivarlo è una buona pratica. Dal terminale, `sudo ufw status` mostra lo stato; per attivarlo, `sudo ufw enable`. Se lavori da remoto, verifica prima le regole: un firewall mal configurato può isolare la connessione.

| Attività | Interfaccia grafica | Terminale |
|---|---|---|
| Aggiornare il sistema | Gestore degli aggiornamenti | `sudo apt update` e `sudo apt upgrade` |
| Installare un programma | Gestore software | `sudo apt install nome` |
| Verificare lo stato del firewall | Impostazioni di sicurezza | `sudo ufw status` |
| Attivare il firewall | Impostazioni di sicurezza | `sudo ufw enable` |
| Controllare lo spazio su disco | Impostazioni di sistema | `df -h` |

## 5. Software: installare, aggiornare, rimuovere

Il gestore software grafico mostra categorie, ricerche e schede delle applicazioni. È il percorso più semplice per chi inizia: cerca il programma, apri la scheda e installa. Il gestore usa lo stesso sistema di pacchetti del terminale, ma nasconde i comandi.

Dal terminale, `apt search parole` cerca nel repository; `sudo apt install nome` installa; `sudo apt remove nome` rimuove il programma; `sudo apt autoremove` elimina le dipendenze non più necessarie. Prima di rimuovere, controlla cosa sta per essere eliminato: `apt remove` può toccare dipendenze condivise. Per un elenco dei pacchetti installati, `apt list --installed`.

Alcune applicazioni sono distribuite come Flatpak, con un ambiente isolato e aggiornamenti propri. Il gestore software può mostrarle; dal terminale si usano `flatpak search`, `flatpak install` e `flatpak run`. Non tutte le applicazioni sono equivalenti: la versione da repository può essere più vecchia, quella Flatpak più aggiornata ma con un pacchettizio diverso. Scegli in base all'uso e verifica che il programma funzioni con i tuoi dati.

| Operazione | Gestore software | Terminale |
|---|---|---|
| Cercare | Ricerca per nome o parola | `apt search parole` |
| Installare | Scheda dell'applicazione, pulsante di installazione | `sudo apt install nome` |
| Aggiornare | Gestore aggiornamenti o gestore software | `sudo apt update` e `sudo apt upgrade` |
| Rimuovere | Scheda, rimozione | `sudo apt remove nome` |
| Pulire le dipendenze | Pulsante di pulizia, se disponibile | `sudo apt autoremove` |

| Uso | Esempio | Nota |
|---|---|---|
| Ufficio | LibreOffice | Documenti, fogli di calcolo e presentazioni |
| Navigazione | Firefox | Browser preinstallato o disponibile nel repository |
| Multimedialità | VLC | Video e audio in formati comuni |
| Grafica | GIMP | Ritocco e elaborazione delle immagini |
| Posta | Thunderbird | Client di posta e calendario |

Installa solo programmi di cui conosci la fonte. Repository aggiuntivi e pacchetti `.deb` esterni possono dare accesso a codice non verificato; se non hai bisogno di una funzionalità specifica, evita di aggiungerli. Prima di installare un pacchetto da una fonte terza, controlla chi lo pubblica e come si aggiorna.

## 6. File, cartelle e permessi

Il filesystem di Linux è organizzato per cartelle. La cartella personale dell'utente è `/home/nomeutente`: ci vivono documenti, immagini e download. La cartella `/etc` contiene le configurazioni del sistema, `/var` i dati variabili come i log, `/usr` i programmi. Un utente normale non deve modificare `/etc` senza una ragione: una configurazione sbagliata può impedire l'avvio.

I permessi decidono chi può leggere, scrivere ed eseguire un file. `ls -l` mostra i permessi, il proprietario e il gruppo. `chmod` cambia i permessi, `chown` cambia il proprietario; `sudo` esegue un comando con i privilegi dell'amministratore. Usa `sudo` solo quando il comando lo richiede: non è un modo per ottenere più spazio o per aggirare un errore.

| Comando | Cosa fa | Attenzione |
|---|---|---|
| `pwd` | Mostra la cartella corrente | Utile per non perdersi |
| `cd ~/Documenti` | Entra in una cartella | Verifica il percorso con `pwd` |
| `ls -l` | Elenca file e permessi | I dettagli aiutano a capire i permessi |
| `mkdir nome` | Crea una cartella | Non sovrascrive una cartella esistente |
| `cp origine destinazione` | Copia un file o una cartella | Sovrascrive se il destinazione esiste |
| `mv origine destinazione` | Sposta o rinomina | Può sovrascrivere un file omonimo |
| `rm file` | Elimina un file | Non va al cestino: è definitivo |
| `chmod +x file` | Rende eseguibile uno script | Usalo solo su file che hai scritto tu |

Un esercizio utile: crea una cartella `esercizio` nella tua cartella personale, entra dentro, scrivi un file con `nano nota.txt`, salva ed esci, copia il file con `cp nota.txt nota-backup.txt`, poi elenca il contenuto con `ls -l`. Se vuoi eliminare, fai prima `ls` e controlla il nome esatto. `rm -r` elimina una cartella e tutto il suo contenuto: è l'operazione più rischiosa della guida.

Prima di operare su più file, verifica il percorso con `pwd` e `ls`. I comandi non chiedono conferma: se hai sbagliato cartella, la cancellazione può essere irreversibile. Il backup di cui parla la sezione successiva è la rete di sicurezza.

## 7. Terminale e scripting

Il terminale è un'interfaccia testuale per il sistema. Non serve diventarne esperti: bastano pochi comandi per muoversi, cercare, collegare output ed eseguire script. `man comando` mostra la documentazione; `comando --help` mostra un sommario rapido.

I comandi base includono `pwd`, `cd`, `ls`, `cat`, `less`, `cp`, `mv`, `rm`, `mkdir`, `find` e `grep`. `grep cerca file` filtra le righe contenenti una parola; `find cartella -name pattern` cerca file. La pipe `|` collega l'output di un comando all'input di un altro: `ls -l | grep txt` mostra solo le righe che contengono `txt`. La redirezione `>` scrive l'output in un file, `>>` aggiunge alla fine.

Un alias abbreviara un comando ricorrente: `alias ll='ls -al'` crea un comando `ll` per l'elenco dettagliato. Dura solo nella sessione corrente. Per renderlo permanente, aggiungi la riga a `~/.bashrc` e applica le modifiche con `source ~/.bashrc`. Se l'alias non funziona, controlla il file e il nome della shell.

Un script è un file di testo con una serie di comandi. La prima riga `#!/bin/bash` indica l'interpretazione; poi si scrivono i comandi, uno per riga. Esempio minimo:

- riga 1: `#!/bin/bash`
- riga 2: `echo "Ciao, $USER"`
- riga 3: `date`

Salvalo come `saluta.sh`, rendi eseguibile con `chmod +x saluta.sh` ed esegui con `./saluta.sh`. Il `./` serve per eseguire uno script nella cartella corrente: senza quel prefisso il sistema cerca nel PATH e può non trovarlo.

| Comando | Esempio | Perché usarlo |
|---|---|---|
| `man` | `man ls` | Leggere la documentazione |
| `grep` | `grep "errore" file.log` | Cercare una parola in un testo |
| `find` | `find ~ -name "*.txt"` | Cercare file per nome |
| Pipe | `ls -l \| grep txt` | Combinare comandi |
| Redirezione | `echo "test" > prova.txt` | Scrivere in un file |
| Alias | `alias ll='ls -al'` | Accorciare un comando abituale |

Un script di controllo può stampare utente, data e spazio su disco: `echo "Utente: $USER"`, `date`, `df -h`. Salvalo, rendi eseguibile ed eseguilo. Prima di lanciare uno script preso da internet, leggi ogni riga: uno script può modificare file, cancellare dati o connettersi a servizi. Non eseguire `sudo` dentro uno script che non hai capito.

## 8. Personalizzare il sistema

La personalizzazione riguarda aspetto e abitudini: tema, icone, font, cursore, pannello, scorciatoie, sfondo e angoli caldi. Le modifiche estetiche hanno un rischio basso; le modifiche a file di sistema o a software di configurazione possono rompere qualcosa. Cambia poco alla volta e annota cosa hai fatto.

Il tema e le icone si scelgono dalle impostazioni o dagli strumenti di personalizzazione. I font influenzano leggibilità: per il testo lungo, un font con buona x-height e buona resa su schermo è più utile di un font decorativo. Le scorciatoie si assegnano dalle impostazioni della tastiera; gli angoli caldi attivano azioni quando il mouse va a un bordo del desktop.

Timeshift crea snapshot del sistema: copie istantanee che permettono di tornare a uno stato precedente dopo un aggiornamento o un errore. È utile, ma non sostituisce un backup dei documenti: dipende da cosa è incluso nello snapshot e da dove sono conservati i file. Programma gli snapshot prima delle modifiche importanti e verifica almeno una volta che il ripristino funziona.

| Cosa personalizzare | Strumento | Rischio |
|---|---|---|
| Tema e icone | Impostazioni o strumenti di temi | Basso, ma font terzi vanno verificati |
| Pannello e scorciatoie | Impostazioni del desktop | Basso: si torna indietro dalle impostazioni |
| Angoli caldi | Impostazioni del desktop | Basso: può attivare azioni involontarie |
| Snapshot di sistema | Timeshift | Medio: non è un backup dei documenti |
| Alias e script | `~/.bashrc` e file di script | Basso se il file è tuo; altrimenti leggilo |

Evita temi e pacchetti di provenienze ignote: un tema può includere file eseguibili o modifiche a configurazioni. Se un programma di personalizzazione chiede privilegi amministratori, leggi cosa sta installando. L'obiettivo è rendere il sistema più piacevole, non più fragile.

## 9. Manutenzione e sicurezza

La manutenzione è una routine, non un evento raro. Aggiorna con regolarità, controlla lo spazio su disco, fai snapshot prima delle modifiche importanti e mantieni un backup separato. Un sistema aggiornato è più sicuro, ma gli aggiornamenti non sostituiscono il backup: se un programma viene rimosso per errore, il snapshot può aiutare; se un disco si guasta, solo una copia esterna salva i dati.

Il backup migliore segue la regola 3-2-1: tre copie dei dati, due supporti diversi, una copia fuori dalla stanza. Per un piccolo uso, bastano una copia su un disco esterno e una su un servizio cloud, con verifica periodica che i file si aprano. Un backup non testato non è un backup: ripristina un file di prova e controlla che sia integro.

Dallo spazio su disco, `df -h` mostra i montaggi e l'uso; `du -sh ~/*` mostra le cartelle della tua home, una per una. Se il disco è pieno, cerca le cartelle più pesanti prima di cancellare qualcosa. `sudo apt autoremove` rimuove dipendenze non più necessarie, ma non è un pulitore magico: controlla l'elenco prima di confermare.

| Attività | Frequenza suggerita | Strumento |
|---|---|---|
| Aggiornare il sistema | Regolarmente, quando c'è un aggiornamento | Gestore aggiornamenti o `apt` |
| Snapshot prima di modifiche importanti | Ogni volta che cambi configurazione o kernel | Timeshift |
| Backup dei documenti | Settimanale o prima di operazioni rischiose | Disco esterno o cloud |
| Verifica del backup | Almeno una volta al mese | Ripristino di un file di prova |
| Controllo spazio disco | Mensile | `df -h` e `du -sh` |

La sicurezza parte dalle abitudini: password uniche, blocco schermo, firewall attivo, aggiornamenti tempestivi. Evita di usare la stessa password per molti servizi e non condividere la password di amministratore. Se il computer è portatile, valuta la cifratura del disco durante l'installazione: protegge i dati se il dispositivo viene rubato, ma va impostata prima e va conservata la parola chiave di recupero.

## 10. Problemi comuni e come affrontarli

La maggior parte dei problemi si affronta leggendo il messaggio d'errore e verificando lo stato del sistema. Non iniziare con comandi forti o con la cancellazione di file: prima identifica cosa non funziona, poi cerca la soluzione sul messaggio esatto.

| Sintomo | Causa probabile | Prima azione |
|---|---|---|
| Il PC non parte dalla USB | Supporto non avviato o impostazioni di avvio | Menu di avvio; verifica la chiave |
| Schermo nero dopo l'installazione | Driver grafico o configurazione | Modalità di ripristino; ripristina un snapshot |
| Wi-Fi non funziona | Driver o firmware mancante | Gestore driver; controlla la rete e il segnale |
| Nessun suono | Volume muto o uscita audio sbagliata | Impostazioni audio; controlla la cuffia |
| Un programma non parte | Dipendenza mancante o errore di avvio | Eseguilo dal terminale e leggi l'errore |
| Disco pieno | File, cache o log ingrossati | `df -h`; cerca le cartelle pesanti |
| Sistema lento all'avvio | Programmi che partono insieme | Impostazioni di avvio; libera spazio |
| Password dimenticata | Account bloccato | Supporto di recupero; backup prima di qualsiasi operazione |

Se un programma non parte, apri il terminale ed esegui il comando: l'errore spesso dice manca una libreria o un percorso. `journalctl` mostra i log del sistema; filtra per il programma o per l'ora dell'errore. I log sono tecnici: non cancellarli per forza, e non usare comandi di pulizia automatica senza capire cosa rimuovono.

In caso di problema grave, prima proteggi i dati: copia ciò che puoi su un supporto esterno. Poi valuta un snapshot, un ripristino o una reinstallazione. La reinstallazione è l'ultima opzione, non la prima: spesso basta correggere un pacchetto, un driver o una configurazione.

## 11. Percorso pratico e checklist

Un manuale si impara facendo. Segui un percorso breve, verificando ogni passaggio prima di passare al successivo:

1. Prova Linux Mint in una sessione live su una USB o in una macchina virtuale.
2. Installa su un disco dedicato o accanto a un sistema esistente, con backup fatto.
3. Aggiorna il sistema e controlla driver e rete.
4. Installa un programma dal gestore software e rimuovilo.
5. Usa il terminale per creare una cartella, un file e uno script minimo.
6. Fai uno snapshot con Timeshift e verifica che esista.
7. Copia i documenti su un supporto esterno e prova un ripristino.
8. Personalizza una sola cosa e controlla che il sistema resti stabile.
9. Leggi i log di un programma che non parte e cerca il messaggio d'errore.
10. Ripeti la sequenza su un altro computer o in una macchina virtuale.

| Livello | Cosa imparare | Esercizio |
|---|---|---|
| Principiante | Installare, aggiornare, usare il desktop | Installare e rimuovere un programma |
| Intermedio | Terminale, permessi, backup | Creare uno script e uno snapshot |
| Avanzato | Partizioni, dual boot, ripristino | Installare accanto a un sistema esistente |

La checklist per un primo sistema è breve: dati copiati, supporto verificato, partizioni scelte con consapevolezza, account con password solida, aggiornamenti installati, rete e audio testati, backup esistente, Timeshift configurato. Se uno di questi punti manca, non è il momento di personalizzare: prima consolida la base.

## Conclusione

Linux Mint non è un trucco da ricordare a memoria: è un insieme di scelte operative. La differenza tra un sistema che funziona e uno che si rompe sta spesso in tre cose: un backup fatto prima, un aggiornamento applicato con criterio e un errore letto invece di nascosto. Usa la live per esplorare, il terminale per capire, lo snapshot per provare e il backup per conservare.

Se il computer è importante, non fare l'ultima prova su di esso. Prima una macchina virtuale, poi una USB, poi il disco principale. La pratica graduale ti insegna più di una lettura completa e riduce il danno quando qualcosa non va come previsto.

Per il resto dell'archivio informatico, la pagina di inizio è la <a href="../informatica/index.html">sezione Informatica</a>.