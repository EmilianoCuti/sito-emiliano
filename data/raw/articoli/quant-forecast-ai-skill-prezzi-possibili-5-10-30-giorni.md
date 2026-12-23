# Quant Forecast AI, la skill che stima i prezzi possibili a 5, 10 e 30 giorni: prova reale e dove acquistarla

<style>
.articolo-testo figure.grafico{margin:2.4rem 0;padding:1.4rem 1.5rem 1.2rem;border:1px solid rgba(23,20,15,.18);background:#f1ebdd}
.articolo-testo figure.grafico .gt{font-family:var(--sans);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:#a23a24;font-weight:700;margin:0 0 1rem}
.articolo-testo figure.grafico svg{width:100%;height:auto;display:block}
.articolo-testo figure.grafico svg text{font-family:var(--sans)}
.articolo-testo figure.grafico figcaption{font-family:var(--sans);font-size:.82rem;line-height:1.55;color:#6d6457;margin-top:1rem}
.articolo-testo figure.foto{margin:2.4rem 0;border:1px solid rgba(23,20,15,.18);background:#17140f}
.articolo-testo figure.foto img{width:100%;height:auto;display:block}
.articolo-testo figure.foto figcaption{font-family:var(--sans);font-size:.82rem;line-height:1.55;color:#6d6457;margin:0;padding:.85rem 1.1rem;background:#f1ebdd}
.articolo-testo .scheda{margin:2.4rem 0;padding:1.4rem 1.5rem 1.2rem;border:1px solid rgba(23,20,15,.18);border-top:3px solid #a23a24;background:#f1ebdd}
.articolo-testo .scheda .gt{font-family:var(--sans);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:#a23a24;font-weight:700;margin:0 0 .8rem}
.articolo-testo .scheda p,.articolo-testo .scheda li{font-family:var(--sans);font-size:.92rem;line-height:1.6}
.articolo-testo .nota-tabella{font-family:var(--sans);font-size:.82rem;line-height:1.55;color:#6d6457}
</style>

Quanto può scendere e quanto può salire un titolo nei prossimi cinque, dieci, trenta giorni? La domanda non ha una risposta certa: ha una distribuzione. **QUANT FORECAST AI** è il progetto che ho costruito in Python per lavorarla: parte da un ticker, un ISIN o il nome di un'azione o di un ETF, scarica dieci anni di dati reali, lancia 20.000 simulazioni per ogni orizzonte con tre motori statistici e restituisce il minimo e il massimo attesi a 5, 10 e 30 giorni di calendario, con gli intervalli dell'80% e del 90%. La versione per agenti AI è in vendita su Agensi a 9 dollari, circa 9 euro.

Qui lo racconto per come è fatto nel codice, con i grafici, una prova reale del 23 dicembre 2026 su ENI.MI e i limiti dichiarati. Nessuna promessa di rendimento: il motore stima dove può arrivare il prezzo, non dove arriverà.

<div class="scheda">
<p class="gt">In breve</p>
<ul>
<li>QUANT FORECAST AI: un'app Python/Streamlit e una skill per agenti AI (pacchetto 1.0.0, 39 file).</li>
<li>Da un ticker, un ISIN o un nome: minimo e massimo attesi a 5, 10 e 30 giorni di calendario, con fascia 80% e 90%.</li>
<li>20.000 simulazioni per orizzonte: Monte Carlo GARCH/EWMA-t (40%), Merton Jump-Diffusion (30%), Block Bootstrap (30%).</li>
<li>Prova reale ENI.MI del 23 dicembre 2026: 24,45 euro; a 30 giorni minimo 23,34 e massimo 25,55.</li>
<li>In vendita su agensi.io a 9 dollari (circa 9 euro), una tantum; tutte le creazioni su agensi.io/creators/emiliano-cuti.</li>
</ul>
</div>

## Che cosa fa, in sei passaggi

Non serve sapere già che cosa chiedere al modello. Si scrive una parola — `ENI.MI`, `VWCE.DE`, `US0378331005`, «Apple» — e la pipeline fa il resto: risolve lo strumento esatto (ticker con il suffisso di mercato, ISIN con il controllo del codice, nome), scarica i dati, li passa ai motori e confeziona il report. Se la ricerca è ambigua non tira a indovinare: «AAPL» restituisce sette quotazioni diverse, la skill le elenca e chiede di scegliere con `--select`.

<figure class="grafico">
<p class="gt">La pipeline, dallo stadio 0 allo stadio 5</p>
<svg viewBox="0 0 720 210" role="img" aria-label="Pipeline in sei stadi: query, risoluzione, dati reali, motori, previsione a 5, 10 e 30 giorni, output">
<rect x="20" y="30" width="104" height="92" fill="#f7f3ea" stroke="#17140f" stroke-width="1.2"/>
<text x="72" y="54" text-anchor="middle" font-size="12.5" font-weight="700" fill="#17140f">S0 Query</text>
<text x="72" y="74" text-anchor="middle" font-size="10.5" fill="#6d6457">ticker · ISIN · nome</text>
<text x="72" y="89" text-anchor="middle" font-size="10.5" fill="#6d6457">come lo conosci</text>
<path d="M125,76 L135,76 M131,72 L135,76 L131,80" stroke="#6d6457" stroke-width="1.4" fill="none"/>
<rect x="136" y="30" width="104" height="92" fill="#f7f3ea" stroke="#17140f" stroke-width="1.2"/>
<text x="188" y="54" text-anchor="middle" font-size="12.5" font-weight="700" fill="#17140f">S1 Risoluzione</text>
<text x="188" y="74" text-anchor="middle" font-size="10.5" fill="#6d6457">strumento esatto,</text>
<text x="188" y="89" text-anchor="middle" font-size="10.5" fill="#6d6457">borsa, valuta</text>
<path d="M241,76 L251,76 M247,72 L251,76 L247,80" stroke="#6d6457" stroke-width="1.4" fill="none"/>
<rect x="252" y="30" width="104" height="92" fill="#f7f3ea" stroke="#17140f" stroke-width="1.2"/>
<text x="304" y="54" text-anchor="middle" font-size="12.5" font-weight="700" fill="#17140f">S2 Dati reali</text>
<text x="304" y="74" text-anchor="middle" font-size="10.5" fill="#6d6457">10 anni OHLCV,</text>
<text x="304" y="89" text-anchor="middle" font-size="10.5" fill="#6d6457">benchmark, notizie</text>
<path d="M357,76 L367,76 M363,72 L367,76 L363,80" stroke="#6d6457" stroke-width="1.4" fill="none"/>
<rect x="368" y="30" width="104" height="92" fill="#f7f3ea" stroke="#17140f" stroke-width="1.2"/>
<text x="420" y="54" text-anchor="middle" font-size="12.5" font-weight="700" fill="#17140f">S3 Motori</text>
<text x="420" y="74" text-anchor="middle" font-size="10.5" fill="#6d6457">quant, tecnica,</text>
<text x="420" y="89" text-anchor="middle" font-size="10.5" fill="#6d6457">storica, macro,</text>
<text x="420" y="104" text-anchor="middle" font-size="10.5" fill="#6d6457">sentiment</text>
<path d="M473,76 L483,76 M479,72 L483,76 L479,80" stroke="#6d6457" stroke-width="1.4" fill="none"/>
<rect x="484" y="30" width="104" height="92" fill="#f7f3ea" stroke="#17140f" stroke-width="1.2"/>
<text x="536" y="54" text-anchor="middle" font-size="12.5" font-weight="700" fill="#17140f">S4 Previsione</text>
<text x="536" y="74" text-anchor="middle" font-size="10.5" fill="#6d6457">5 / 10 / 30 giorni</text>
<text x="536" y="89" text-anchor="middle" font-size="10.5" fill="#6d6457">fascia 80% e 90%</text>
<path d="M589,76 L599,76 M595,72 L599,76 L595,80" stroke="#6d6457" stroke-width="1.4" fill="none"/>
<rect x="600" y="30" width="104" height="92" fill="#a23a24" stroke="#a23a24" stroke-width="1.2"/>
<text x="652" y="54" text-anchor="middle" font-size="12.5" font-weight="700" fill="#f7f3ea">S5 Output</text>
<text x="652" y="74" text-anchor="middle" font-size="10.5" fill="#f7f3ea">JSON, Markdown,</text>
<text x="652" y="89" text-anchor="middle" font-size="10.5" fill="#f7f3ea">app, SQLite</text>
<text x="20" y="152" font-size="12.5" fill="#6d6457">Ogni numero esce da dati di mercato reali (yfinance, GDELT, OpenFIGI, Finnhub, Alpha Vantage):</text>
<text x="20" y="172" font-size="12.5" fill="#6d6457">nessun modello linguistico inventa prezzi, e il sentiment resta un indicatore separato.</text>
</svg>
<figcaption>I sei stadi della skill, come dichiarati nel pacchetto 1.0.0. L'output è un report Markdown più un JSON; facoltativo il salvataggio in SQLite.</figcaption>
</figure>

Le fonti sono pubbliche. **yfinance** porta i dati di mercato (storico OHLCV, quotazione, benchmark, composizione degli ETF, analisti, notizie di base); **GDELT** le notizie globali; **exchange-calendars** il calendario ufficiale delle borse, così i «5 giorni» sono il numero giusto di sedute di quel mercato (XMIL per Milano, XETR per Xetra, XNYS per New York). Tre fonti opzionali — OpenFIGI, Finnhub, Alpha Vantage — si attivano se l'utente mette una chiave gratuita nel file `.env`; il sentiment può usare anche Gemini. Senza nessuna chiave il programma funziona lo stesso: yfinance, GDELT e un motore lessicale finanziario locale.

## Tre motori, un solo corridoio

Il numero che interessa — fin dove può arrivare il prezzo — non esce da un solo modello. Il motore quantitativo è un ensemble a tre pesi dichiarati: 40% Monte Carlo GARCH(1,1)/EWMA con innovazioni Student-t, 30% Merton Jump-Diffusion per i salti improvvisi, 30% Moving Block Bootstrap sui rendimenti storici reali, che conserva asimmetria e cluster di volatilità.

<figure class="grafico">
<p class="gt">I pesi dell'ensemble: 40 / 30 / 30 su 20.000 simulazioni per orizzonte</p>
<svg viewBox="0 0 720 228" role="img" aria-label="Pesi dell'ensemble: 40 per cento Monte Carlo GARCH/EWMA-t, 30 per cento Merton Jump-Diffusion, 30 per cento Block Bootstrap, su 20.000 simulazioni per orizzonte">
<rect x="20" y="24" width="272" height="46" fill="#a23a24"/>
<rect x="292" y="24" width="204" height="46" fill="#17140f"/>
<rect x="496" y="24" width="204" height="46" fill="#6d6457"/>
<text x="156" y="55" text-anchor="middle" font-size="22" font-weight="700" fill="#f7f3ea">40%</text>
<text x="394" y="55" text-anchor="middle" font-size="22" font-weight="700" fill="#f7f3ea">30%</text>
<text x="598" y="55" text-anchor="middle" font-size="22" font-weight="700" fill="#f7f3ea">30%</text>
<rect x="20" y="94" width="14" height="14" fill="#a23a24"/>
<text x="44" y="106" font-size="13" fill="#17140f">Monte Carlo GARCH(1,1)/EWMA con innovazioni Student-t: code pesanti, volatilità che cambia</text>
<rect x="20" y="121" width="14" height="14" fill="#17140f"/>
<text x="44" y="133" font-size="13" fill="#17140f">Merton Jump-Diffusion: salti improvvisi ed eventi estremi</text>
<rect x="20" y="148" width="14" height="14" fill="#6d6457"/>
<text x="44" y="160" font-size="13" fill="#17140f">Moving Block Bootstrap sui rendimenti storici reali: asimmetria e cluster di volatilità</text>
<text x="20" y="207" font-size="12.5" fill="#6d6457">20.000 simulazioni per orizzonte. I pesi sono dichiarati come ipotesi sperimentali, non come ottimi universali.</text>
</svg>
<figcaption>I pesi sono un'ipotesi sperimentale dichiarata nel report e nella metodologia, non un ottimo universale. Il confronto con i modelli di riferimento è nel backtest.</figcaption>
</figure>

Ogni simulazione registra tre cose separate: il minimo raggiunto lungo il percorso, il massimo raggiunto lungo il percorso (tenendo conto anche dell'escursione intra-day mediana storica) e il prezzo di chiusura finale. Nascono così due numeri diversi che il report tiene distinti: gli **estremi** — il minimo e il massimo che il titolo può toccare in qualunque momento dell'orizzonte — e la **chiusura mediana**, dove il titolo finisce dopo le sedute. Il sentiment, il trend tecnico e il quadro macro sono indicatori qualitativi separati: non spostano di un centesimo i prezzi numerici.

## La prova reale: ENI.MI, 23 dicembre 2026

Ho eseguito la skill il 23 dicembre 2026 su **ENI.MI** (Eni S.p.A., Borsa di Milano, XMIL, euro, settore Energy): 2.540 sedute di storico, dieci anni esatti dal 23 dicembre 2016. Prezzo al momento dell'esecuzione: 24,45 euro, -0,31% nella giornata (rilevazione 15:52 UTC). La tabella sotto riporta i tre orizzonti come li stampa il report.

<figure class="foto">
<img src="../assets/app-skill/quantforecast-risultato.jpg" alt="Schermata dell'app QUANT FORECAST AI con il risultato per ENI.MI: prezzo 24,45 euro, variazione -0,31%, tre card con minimo e massimo previsti a 5, 10 e 30 giorni">
<figcaption>La schermata dell'app Streamlit al termine dell'analisi: in alto lo strumento risolto, sotto le tre card con minimo e massimo attesi per 5, 10 e 30 giorni e la tabella dei quantili. Rilevazione del 23 dicembre 2026 (ore 15:48 UTC): i numeri cambiano a ogni esecuzione perché cambia il prezzo.</figcaption>
</figure>

| Orizzonte | Sedute (XMIL) | Minimo centrale | Massimo centrale | Fascia 80% | Chiusura mediana |
|---|---|---|---|---|---|
| 5 giorni | 1 | 24,21 (-1,01%) | 24,63 (+0,70%) | 23,72 – 25,11 | 24,46 |
| 10 giorni | 3 | 24,02 (-1,78%) | 24,85 (+1,61%) | 23,31 – 25,57 | 24,49 |
| 30 giorni | 18 | 23,34 (-4,57%) | 25,55 (+4,48%) | 21,64 – 27,42 | 24,50 |

<p class="nota-tabella">Esecuzione del 23 dicembre 2026, ore 17:08, prezzo 24,455 euro. L'ultima seduta dell'orizzonte: 28 dicembre 2026 a cinque giorni, 2 gennaio 2027 a dieci, 22 gennaio 2027 a trenta. «Fascia 80%»: dal p10 del minimo al p90 del massimo simulati (nel report: Min 80% e Max 80%, p10–p90). Incertezza: bassa, bassa, moderata. Valori in euro.</p>

<figure class="grafico">
<p class="gt">ENI.MI, 23 dicembre 2026: dove può andare il prezzo a 5, 10 e 30 giorni</p>
<svg viewBox="0 0 720 366" role="img" aria-label="ENI.MI, 23 dicembre 2026: prezzo attuale 24,46 euro; intervalli centrali e fascia 80 per cento a 5, 10 e 30 giorni.">
<line x1="130.0" y1="40" x2="130.0" y2="262" stroke="#e2d9c7" stroke-width="1"/>
<text x="130.0" y="282" text-anchor="middle" font-size="12" fill="#6d6457">21</text>
<line x1="210.0" y1="40" x2="210.0" y2="262" stroke="#e2d9c7" stroke-width="1"/>
<text x="210.0" y="282" text-anchor="middle" font-size="12" fill="#6d6457">22</text>
<line x1="290.0" y1="40" x2="290.0" y2="262" stroke="#e2d9c7" stroke-width="1"/>
<text x="290.0" y="282" text-anchor="middle" font-size="12" fill="#6d6457">23</text>
<line x1="370.0" y1="40" x2="370.0" y2="262" stroke="#e2d9c7" stroke-width="1"/>
<text x="370.0" y="282" text-anchor="middle" font-size="12" fill="#6d6457">24</text>
<line x1="450.0" y1="40" x2="450.0" y2="262" stroke="#e2d9c7" stroke-width="1"/>
<text x="450.0" y="282" text-anchor="middle" font-size="12" fill="#6d6457">25</text>
<line x1="530.0" y1="40" x2="530.0" y2="262" stroke="#e2d9c7" stroke-width="1"/>
<text x="530.0" y="282" text-anchor="middle" font-size="12" fill="#6d6457">26</text>
<line x1="610.0" y1="40" x2="610.0" y2="262" stroke="#e2d9c7" stroke-width="1"/>
<text x="610.0" y="282" text-anchor="middle" font-size="12" fill="#6d6457">27</text>
<line x1="690.0" y1="40" x2="690.0" y2="262" stroke="#e2d9c7" stroke-width="1"/>
<text x="690.0" y="282" text-anchor="middle" font-size="12" fill="#6d6457">28</text>
<line x1="130.0" y1="262" x2="690.0" y2="262" stroke="#17140f" stroke-width="1.6"/>
<text x="690.0" y="300" text-anchor="end" font-size="11.5" fill="#6d6457">prezzo (EUR)</text>
<rect x="347.8" y="65" width="110.8" height="26" rx="3" fill="#e6dbc5"/>
<rect x="386.6" y="65" width="33.6" height="26" rx="3" fill="#a23a24"/>
<text x="118" y="76" text-anchor="end" font-size="14" font-weight="700" fill="#17140f">5 giorni</text>
<text x="118" y="93" text-anchor="end" font-size="10.5" fill="#6d6457">1 seduta</text>
<text x="403.4" y="59" text-anchor="middle" font-size="11" font-weight="700" fill="#17140f">24,21 – 24,63</text>
<rect x="314.4" y="133" width="181.5" height="26" rx="3" fill="#e6dbc5"/>
<rect x="371.5" y="133" width="66.4" height="26" rx="3" fill="#a23a24"/>
<text x="118" y="144" text-anchor="end" font-size="14" font-weight="700" fill="#17140f">10 giorni</text>
<text x="118" y="161" text-anchor="end" font-size="10.5" fill="#6d6457">3 sedute</text>
<text x="404.7" y="127" text-anchor="middle" font-size="11" font-weight="700" fill="#17140f">24,02 – 24,85</text>
<rect x="181.2" y="201" width="462.1" height="26" rx="3" fill="#e6dbc5"/>
<rect x="316.9" y="201" width="177.1" height="26" rx="3" fill="#a23a24"/>
<text x="118" y="212" text-anchor="end" font-size="14" font-weight="700" fill="#17140f">30 giorni</text>
<text x="118" y="229" text-anchor="end" font-size="10.5" fill="#6d6457">18 sedute</text>
<text x="405.5" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#17140f">23,34 – 25,55</text>
<line x1="406.4" y1="26" x2="406.4" y2="262" stroke="#17140f" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="414.4" y="17" font-size="12.5" font-weight="700" fill="#17140f">Prezzo attuale 24,45 EUR</text>
<rect x="20" y="294" width="16" height="12" fill="#a23a24"/>
<text x="44" y="305" font-size="12" fill="#6d6457">intervallo centrale: minimo e massimo attesi (mediana dei minimi e dei massimi)</text>
<rect x="20" y="314" width="16" height="12" fill="#e6dbc5"/>
<text x="44" y="325" font-size="12" fill="#6d6457">fascia 80%: dal p10 del minimo al p90 del massimo simulati</text>
<line x1="20" y1="340" x2="36" y2="340" stroke="#17140f" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="44" y="345" font-size="12" fill="#6d6457">prezzo attuale al momento dell'esecuzione</text>
</svg>
<figcaption>Le barre rosse sono l'intervallo centrale (minimo e massimo attesi); la fascia chiara è l'80% delle simulazioni. Dati dell'esecuzione del 23 dicembre 2026, ore 17:08, prezzo 24,45 euro. Sono quantili simulati ex-ante, non previsioni puntuali.</figcaption>
</figure>

Letto in euro: a cinque giorni (una sola seduta, fino al 28 dicembre) il minimo centrale è 24,21 e il massimo 24,63, un'escursione dell'1,71% attorno al prezzo attuale. A dieci giorni (tre sedute, fino al 2 gennaio) si va da 24,02 a 24,85, il 3,39%. A trenta giorni (18 sedute, fino al 22 gennaio) la forchetta si allarga a 23,34–25,55, il 9,05% del prezzo. La fascia dell'80% dice quanto possono scappare gli estremi: a cinque giorni tra 23,72 e 25,11, a un mese tra 21,64 e 27,42. E la fascia al 90% (p5–p95) allarga ancora: 23,57–25,28 a cinque giorni; 23,03–25,86 a dieci; 21,02–28,11 a trenta. L'incertezza, come la chiama il report, passa da «bassa» nei due orizzonti brevi a «moderata» a un mese.

Il contesto: il tecnico è «Rialzista (Debole)» — RSI a 52,1, ADX a 17,8, MACD con istogramma positivo — il macro è «Risk-On» (VIX a 16,7, curva USA 10 anni-3 mesi a +69 punti base), il sentiment notizie è «non disponibile»: zero articoli nel periodo osservato. Il report lo scrive tra i dati mancanti, invece di riempire il vuoto con un giudizio.

## Dentro il cruscotto: i grafici e i numeri del rischio

Nell'app, sotto le card, c'è il resto della lettura: il grafico con le candele, le medie mobili a 20, 50 e 200 giorni, le bande di Bollinger, i supporti e le resistenze e i corridoi previsionali a 5, 10 e 30 giorni; più in basso la distribuzione delle 20.000 simulazioni e i percorsi campione.

<figure class="foto">
<img src="../assets/app-skill/quantforecast-grafico.jpg" alt="Grafico dell'app: candele giornaliere di ENI.MI con medie mobili, bande di Bollinger, corridoi previsionali a 5, 10 e 30 giorni e pannello RSI">
<figcaption>Lo storico di ENI.MI con indicatori e corridoi previsionali (5 / 10 / 30 giorni), RSI e volumi. Il cono a destra è la proiezione: le fasce previsionali a 5, 10 e 30 giorni. Schermata dell'app del 23 dicembre 2026.</figcaption>
</figure>

<figure class="foto">
<img src="../assets/app-skill/quantforecast-distribuzioni.jpg" alt="Distribuzioni simulate a 5 giorni su 20.000 simulazioni e campione di percorsi simulati GARCH/EWMA Student-t a 18 sedute">
<figcaption>In alto la distribuzione simulata a 5 giorni (20.000 simulazioni): in rosso i minimi, in verde i massimi raggiunti lungo il percorso, con la linea del prezzo attuale (24,45); in basso un campione di percorsi simulati con GARCH(1,1)/EWMA Student-t su 18 sedute. Schermata dell'app del 23 dicembre 2026.</figcaption>
</figure>

Dal report, altri numeri del titolo il 23 dicembre: volatilità annualizzata storica 26,8%, EWMA 28,3%, Parkinson 19,6%; beta verso il FTSE MIB 0,84; VaR giornaliero al 95% -2,41% e CVaR -4,01%; asimmetria -1,71 e curtosi in eccesso 26,5 (code molto più spesse di una normale); massimo storico 27,65 del 23 ottobre 2026, a 11,56% dal livello attuale; perdita massima storica dal picco -64,9%. Supporti a 23,57, 22,93 e 22,31; resistenze a 24,80, 25,45 e 26,23.

## Il backtest: quanto vale quella fascia

La fascia dell'80% non è una garanzia: è un'affermazione che si può verificare. Il backtest walk-forward rifà la previsione su date del passato, senza guardare avanti, e confronta il risultato con quello che è successo davvero. Ho eseguito la prova il 23 dicembre 2026 su ENI.MI, orizzonte 10 giorni, 14 date di origine, 3.000 simulazioni per data: la fascia 80% dell'ensemble ha intercettato sia il minimo sia il massimo reali nel 71,4% dei casi (10 su 14), la fascia 90% nell'85,7% (12 su 14); l'accuratezza direzionale — chiusura sopra o sotto il prezzo di partenza — è del 64,3% (9 su 14). La banda centrale, quella «rossa» del grafico, gli estremi reali li ha presi 0 volte su 14: contiene la mediana dei minimi e dei massimi simulati, non gli estremi effettivi. È per questo che il report parla di intervallo centrale e non di intervallo di confidenza; e per questo che la fascia da guardare è quella dell'80% e del 90%. Nella stessa prova il modello di riferimento (Monte Carlo GBM) si ferma al 71,4% sulla fascia 90% e al 50% sull'accuratezza direzionale.

## Come si usa

Si usa in due modi: dal terminale con `qf_cli.py`, oppure lasciando che l'agente carichi la skill dal SKILL.md e la esegua per te.

<pre><code>python qf_cli.py &quot;ENI.MI&quot;
python qf_cli.py &quot;VWCE.DE&quot; --outdir &quot;out/quant-forecast/VWCE.DE&quot;
python qf_cli.py &quot;AAPL&quot; --resolve-only
python qf_cli.py &quot;AAPL&quot; --select AAPL
python qf_cli.py &quot;ENI.MI&quot; --backtest --backtest-horizon 10</code></pre>

`--outdir` scrive `<TICKER>_forecast.json` e `<TICKER>_forecast.md`; il report Markdown esce anche da solo su stdout. I codici d'uscita: `0` analisi riuscita, `2` errore (strumento non trovato, dati insufficienti, rete), `3` query ambigua (rilancia con `--select N` o `--select TICKER`). `--sims` cambia il numero di simulazioni (default 20.000, minimo 2.000), `--no-save` evita di scrivere in SQLite, `--force-refresh` ignora la cache di 30 minuti.

Un estratto del report (righe riunite), la parte qualitativa che accompagna i numeri:

<pre><code>## Analisi tecnica

Trend: Rialzista (Debole, score 30,0)
RSI14 52,07 · MACD hist 0,0971 · ADX14 17,80 · ATR% 2,19
Supporti: 23,57, 22,93, 22,31
Resistenze: 24,80, 25,45, 26,23

## Contesto macro

Regime: Risk-On · Rischio sistematico: Basso
VIX: 16,72 · Curva 10Y-3M: 69 bp</code></pre>

Serve Python 3.10 o superiore e `pip install -r requirements.txt` (streamlit, plotly, numpy, pandas, scipy, statsmodels, arch, yfinance, exchange-calendars, requests, python-dotenv, pytest). Per la parte grafica umana: `run_windows.bat` su Windows oppure `python -m streamlit run app.py`, poi `http://localhost:8501`.

<figure class="foto">
<img src="../assets/app-skill/quantforecast-home.jpg" alt="Schermata iniziale dell'app QUANT FORECAST AI: campo di ricerca per ticker, ISIN o nome, pulsante CALCOLA PREVISIONE e riquadro di benvenuto">
<figcaption>L'app appena aperta: si scrive il ticker, l'ISIN o il nome e si preme CALCOLA PREVISIONE. Il riquadro conferma che non serve caricare dataset a mano: la skill risolve lo strumento e scarica i dati da sola.</figcaption>
</figure>

## Che cosa non fa

- **Nessuna previsione puntuale.** Il minimo e il massimo sono estremi condizionali: dicono dove il prezzo può andare, non dove andrà.
- **Nessuna «probabilità di rialzo».** Le fasce 80% e 90% sono quantili simulati ex-ante a copertura nominale; la copertura empirica la misura il backtest.
- **Il sentiment non tocca i prezzi.** Resta un indicatore qualitativo separato, anche quando è disponibile.
- **Niente cripto, forex o intraday.** Il motore copre azioni e ETF quotati, con orizzonti da 5 a 30 giorni di calendario.
- **Nessun dato inventato.** Se una fonte non risponde, il report lo scrive: «Sentiment notizie non disponibile», con «affidabilità copertura: assente», tra gli «Avvisi sui dati».
- **I pesi sono un'ipotesi sperimentale**, non un ottimo universale.
- **Non è consulenza finanziaria.** Strumento di analisi, non raccomandazione.

## Dove trovarlo e acquistarlo

La scheda ufficiale è questa: <a href="https://www.agensi.io/skills/quant-forecast-ai" target="_blank" rel="noopener noreferrer">agensi.io/skills/quant-forecast-ai</a>. Prezzo: **9 dollari, una tantum** (circa 9 euro), pagamento con carta via Stripe e garanzia di rimborso. L'acquisto include il pacchetto completo — 39 file: la skill, il CLI, il motore, l'app Streamlit, i test automatici, il README e la licenza EULA commerciale 1.0.0.

Tutte le altre mie creazioni sono sul profilo Agensi <a href="https://www.agensi.io/creators/emiliano-cuti" target="_blank" rel="noopener noreferrer">agensi.io/creators/emiliano-cuti</a>: basta cercare il mio nome (Emiliano Cuti) su <a href="https://www.agensi.io/" target="_blank" rel="noopener noreferrer">agensi.io</a> oppure andare direttamente alla skill che interessa. Oltre a Quant Forecast AI, il profilo elenca (prezzi del 23 dicembre 2026):

| Skill | Prezzo |
|---|---|
| AlertETF | 9 $ |
| Portafoglio da rivista | 9 $ |
| Paroliamo | 5 $ |
| Fonti primarie it | 5 $ |
| Italian Municipal Data Suite (Triade) | 2 $ |
| ETF Comparator | 1 $ |
| Phishing fraud surface map | 1 $ |
| Hardware quality anti fake check | 1 $ |
| Alexa smart display control | 1 $ |

Di **ETF Comparator**, il confronto tra ETF UCITS, ho scritto un articolo a parte: <a href="etf-comparator-skill-ucits.html">ETF Comparator, la skill che confronta i veri pari di un ETF UCITS</a>.

Il conto che la skill permette di fare è quello giusto: non «quanto salirà ENI», ma «dove può stare il prezzo nei prossimi 5, 10, 30 giorni, con quale ampiezza e con quali dati mancanti». Il resto — la decisione — resta di chi investe.

*Fonti: scheda Agensi di quant-forecast-ai (https://www.agensi.io/skills/quant-forecast-ai) e profilo creator agensi.io/creators/emiliano-cuti, consultati il 23 dicembre 2026; pacchetto quant-forecast-ai 1.0.0 (SKILL.md, README.md, LICENSE/EULA, 39 file, 16 test); esecuzione reale del 23 dicembre 2026 su ENI.MI (CLI qf_cli.py, ore 17:08, e app Streamlit, ore 15:48–15:52 UTC), JSON e report conservati; backtest walk-forward del 23 dicembre 2026 (14 origini, orizzonte 10 giorni, 3.000 simulazioni per data); dati di mercato yfinance al 23 dicembre 2026. I valori citati sono quelli osservati nell'esecuzione, non previsioni né valutazioni assolute.*
