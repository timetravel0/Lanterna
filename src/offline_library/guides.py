"""Original Lanterna guides module (CC BY-SA 4.0).

Purpose: practical home/family guides written for Lanterna, IT/EN.
Inputs: none. Outputs: Document records. Residual: guides grow from
real family questions and the 50-question gate, reviewed before release.
"""
from .content import Document

_G = "Guida originale Lanterna"
_E = "Original Lanterna guide"
_L = "CC BY-SA 4.0"

def _d(i, t, lang, area, body):
    return Document(i, t, lang, area, "guida" if lang == "it" else "guide",
                    body, _G if lang == "it" else _E, _L)

GUIDES = [
 _d("guida-febbre-bambino","Febbre in un bambino: cosa fare","it","Salute","Misura la temperatura, fai bere spesso, vesti leggero e non coprire troppo. Paracetamolo o ibuprofene solo secondo peso ed età indicati dal pediatra o dal foglietto. Chiama subito i soccorsi se il bambino ha pochi mesi, è sonnolento, respira male, ha convulsioni o macchie che non sbiancano premendo. Informazione generale, non consulenza medica."),
 _d("guide-child-fever","Fever in a child: what to do","en","Health","Measure temperature, offer fluids often, dress lightly and do not over-cover. Paracetamol or ibuprofen only by weight and age as your paediatrician or leaflet says. Call emergency services at once for a very young baby, drowsiness, breathing trouble, seizures or a rash that does not fade under pressure. General information, not medical advice."),
 _d("guida-taglio","Taglio che sanguina: primi passi","it","Salute","Premi forte con garza pulita per 10 minuti senza sollevare per controllare. Solleva la parte ferita sopra il cuore. Se il sangue non si ferma, il taglio è profondo o vedi tendini, chiama i soccorsi. Poi lava, disinfetta e copri. Informazione generale, non consulenza medica."),
 _d("guida-soffocamento","Persona che soffoca per cibo","it","Salute","Se tossisce forte, incoraggiala a tossire. Se non respira o non parla: 5 colpi tra le scapole, poi 5 compressioni addominali, alternando. Chiama i soccorsi subito. Per neonati: colpi sulla schiena e compressioni toraciche, mai addominali. Formati con un corso di primo soccorso."),
 _d("guida-corrente-manca","Manca la corrente in casa","it","Casa","Controlla il quadro elettrico e se manca anche ai vicini. Spegni elettrodomestici sensibili, tieni frigo e freezer chiusi, usa torce e non candele vicino a tende. Se senti odore di bruciato o vedi scintille, stacca tutto e chiama i soccorsi."),
 _d("guide-power-out","Power cut at home","en","Home","Check the breaker panel and whether neighbours are out too. Switch off sensitive appliances, keep fridge and freezer shut, use torches not candles near curtains. Burning smell or sparks: switch everything off and call emergency services."),
 _d("guida-riscaldamento","Caldaia in blocco: controlli sicuri","it","Casa","Controlla pressione dell'acqua (circa 1-1,5 bar a freddo), gas aperto, termostato e batterie. Riarmo una sola volta dal pulsante di reset. Se senti odore di gas: non toccare interruttori, apri le finestre, esci e chiama i soccorsi. Mai aprire la caldaia da soli."),
 _d("guida-muffa","Muffa in bagno e in camera","it","Casa","Ventila ogni giorno, asciuga le superfici, ripara le perdite: la muffa vive di umidità. Pulisci piccole macchie con detergente e guanti, arieggiando. Macchie grandi o dietro mobili: cerca la causa (condensa o infiltrazione) prima di riverniciare."),
 _d("guida-scarico","Scarico intasato senza prodotti forti","it","Casa","Togli capelli e residui dalla piletta, versa acqua bollente lentamente, usa ventosa con acqua nel lavello e straccio sul troppo-pieno. Smonta e pulisci il sifone con secchio sotto. Evita miscele di prodotti chimici: possono liberare gas pericolosi."),
 _d("guida-uova","Uova: fresche o da buttare","it","Cucina","Metti l'uovo in acqua: se affonda piatto è fresco, se si solleva è vecchio, se galleggia buttalo. Controlla data e guscio integro, conserva in frigo e cuoci bene per bambini, anziani e in gravidanza."),
 _d("guida-riso","Riso cotto: conservarlo sicuro","it","Cucina","Raffredda il riso cotto in fretta, mettilo in frigo entro un'ora e mangialo entro un giorno, riscaldandolo una sola volta finché fuma. Il riso lasciato a temperatura ambiente può far crescere batteri che la cottura non elimina."),
 _d("guide-rice","Cooked rice: store it safely","en","Cooking","Cool cooked rice quickly, refrigerate within an hour and eat within a day, reheating once until steaming. Rice left at room temperature can grow bacteria that reheating does not kill."),
 _d("guida-congelare","Congelare senza sprechi","it","Cucina","Porzioni piccole e piatte, etichetta con nome e data, via l'aria dai sacchetti. Verdure sbollentate prima, carne e pesce ben chiusi. Scongela in frigo, mai sul piano per ore, e non ricongelare crudo ciò che hai scongelato."),
 _d("guida-orto-semina","Orto sul balcone: partire bene","it","Giardino","Sole almeno 6 ore, vasi con fori e sottovaso, terriccio buono e annaffiature regolari al mattino. Facili per iniziare: insalata, ravanelli, erbe aromatiche, pomodorini. Semina poco e spesso invece di tutto insieme."),
 _d("guida-piante-acqua","Quanta acqua alle piante in vacanza","it","Giardino","Annaffia a fondo prima di partire, raggruppa i vasi all'ombra, pacciama la superficie e usa bottiglie rovesciate con tappo forato o cordini in acqua per pochi giorni. Oltre una settimana serve una persona di fiducia."),
 _d("guida-bici-catena","Catena bici rumorosa o secca","it","Auto/Bici","Pulisci la catena con straccio e sgrassatore, asciuga, poi una goccia di olio per catena su ogni maglia girando i pedali all'indietro. Togli l'eccesso: troppo olio raccoglie sporco e fa più rumore."),
 _d("guida-auto-batteria","Auto che non parte: batteria scarica","it","Auto/Bici","Luci deboli e motorino lento indicano batteria scarica. Cavi: positivo con positivo, negativo sul metallo del motore dell'auto scarica, mai sul polo negativo. Avvia l'auto buona, aspetta, poi prova. Se non sai, chiama soccorso stradale: l'elettronica moderna si danneggia facilmente."),
 _d("guida-documenti-casa","Documenti di casa da tenere pronti","it","Casa","In una cartella (e copia nel vault Lanterna): documenti identità, tessera sanitaria, contratti luce/gas/acqua, assicurazioni, garanzie elettrodomestici, numeri utili e contatti emergenza. Aggiorna a ogni cambio e dillo a un familiare."),
 _d("guida-blackout-kit","Kit blackout di casa in una scatola","it","Casa","Torce e pile, radio a pile o manovella, acqua per tre giorni, cibo che non richiede cottura, farmaci essenziali, power bank carico, contanti piccoli, copie documenti. Controlla scadenze ogni sei mesi."),
 _d("guide-blackout-kit","Home blackout kit in one box","en","Home","Torches and batteries, battery or wind-up radio, water for three days, no-cook food, essential medicines, charged power bank, small cash, document copies. Check expiry dates every six months."),
 _d("guida-bambini-sole","Bambini al sole senza scottature","it","Salute","Ombra nelle ore centrali, cappello, maglietta e crema solare 50+ riapplicata ogni due ore e dopo il bagno. I neonati sotto i sei mesi stanno all'ombra, senza crema come unica protezione. Fai bere spesso."),
 _d("guida-insetti","Puntura di vespa o ape","it","Salute","Allontana il pungiglione raschiando con una carta, non schiacciarlo. Freddo sulla zona, antistaminico se serve. Soccorsi subito se manca il respiro, gonfiano labbra/lingua o ci sono capogiri: può essere allergia grave."),
 _d("guida-riciclo","Raccolta differenziata senza errori","it","Casa","Svuota e sciacqua appena i contenitori, separa materiali misti quando puoi, carta pulita e asciutta, vetro senza tappi. Le regole cambiano per comune: salva nel vault Lanterna la pagina del tuo comune."),
 _d("guida-compost","Compost domestico senza odori","it","Giardino","Alterna strati umidi (scarti cucina) e secchi (foglie, cartone), mantieni umido come una spugna strizzata e gira ogni tanto. Niente carne, latticini o oli. Odore forte significa troppo umido: aggiungi materiale secco."),
]

GUIDES += [
 _d('guida-cassetto','Divisori per un cassetto','it','Casa','Misura larghezza, profondità e altezza interna. Prova due strisce di cartone poco più basse del bordo. Su una segna due tacche a un terzo e due terzi, sulle traverse una tacca centrale. Incastra le strisce con le aperture su lati opposti. Prima di riempire i sei scomparti verifica che il cassetto scorra.'),
 _d('guida-fodera','Misurare una fodera per cuscino','it','Casa','Misura il cuscino disteso. Per una fodera a busta da 40 cm prepara una striscia larga 42 cm e lunga 104 cm. Ripiega due volte di un centimetro i lati corti e cuci gli orli. Con il diritto verso interno ripiega 30 cm da ogni lato sul centro. Controlla che i lembi si sovrappongano di 20 cm. Cuci i lati aperti a un centimetro dal bordo e rivolta.'),
 _d('guida-semi','Quanti semi germogliano?','it','Scuola','Disponi dieci semi di crescione su carta umida, in due file da cinque. Controlla ogni giorno e annota quanti mostrano la prima radice. Se ne germogliano otto su dieci, la percentuale è 80%. Ripeti la prova con un secondo gruppo e confronta i risultati.'),
]
