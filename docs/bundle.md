# Bundle RC
Python 3.12, packaging/build.sh con sh o packaging/build.ps1 in PowerShell. Output in release. Copiare il solo eseguibile in una cartella scrivibile e aprirlo con doppio clic. Su Linux controllare il permesso di esecuzione. I dati restano in dist accanto al file. Su supporti in sola lettura usare una copia sul disco locale.

Build non firmate. SmartScreen e Gatekeeper possono impedire l'avvio. Non disattivare le protezioni. Preferire compilazione locale da sorgente verificato o attendere una release firmata. Il workflow esegue test e verifica di avvio su tre sistemi, senza pubblicare release.
