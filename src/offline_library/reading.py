"""Original measured diagrams, CC BY-SA 4.0, and local reading tools."""


def diagram(key):
    shapes = {
        "guida-cassetto": '<rect x="5" y="5" width="180" height="90"/><path d="M65 5v90 M125 5v90 M5 50h180"/>',
        "guida-fodera": '<rect x="5" y="5" width="180" height="90"/><rect x="50" y="5" width="90" height="90" fill="#f5b942" fill-opacity=".35"/><text x="69" y="54" stroke="none" fill="currentColor">20 cm</text>',
        "guida-semi": "".join(
            f'<circle cx="{20 + 38 * (i % 5)}" cy="{25 + 45 * (i // 5)}" r="10"/>'
            for i in range(10)
        ),
    }
    if key not in shapes:
        return ""
    return (
        '<svg width="230" viewBox="0 0 190 100" fill="none" stroke="currentColor" role="img" aria-label="Schema della guida">'
        + shapes[key]
        + "</svg><small>HiddenBytes · CC BY-SA 4.0</small>"
    )


CONTROLS = """<style>button{padding:10px;margin:4px;border-radius:9px}input{box-sizing:border-box}
@media print{form,nav,footer,a,button,.badge{display:none}body,article,small{color:black!important;background:white!important}article{break-inside:avoid}}</style>
<nav><button onclick="document.body.style.fontSize=document.body.style.fontSize?'':'145%'">A+</button>
<button onclick="readLocal()">Leggi / Read</button><button onclick="window.speechSynthesis?.cancel()">Stop</button>
<button onclick="print()">Stampa / Print</button>
<a href="?kids=1">Scuola / Kids</a> · <a href="?">Tutti / All</a></nav>
<script>
function readLocal(){
 const text=document.querySelector('article')?.innerText
 const voice=window.speechSynthesis?.getVoices().find(v=>v.localService&&v.lang.startsWith(document.documentElement.lang))
 if(!voice||!text){alert('Seleziona una scheda e verifica le voci locali / Local voice and article required');return}
 const msg=new SpeechSynthesisUtterance(text)
 msg.voice=voice
 speechSynthesis.speak(msg)
}
</script>"""
