# Exercici 10: sortida estructurada en JSON

**Objectiu:** obtenir respostes que un programa pugui llegir. Quan un LLM forma part d'una aplicació, la resposta sovint ha de ser JSON vàlid, no text lliure.

**Predicció (abans de començar):** si demaneu al model que respongui en JSON, la resposta es podrà llegir directament amb `json.loads`?

**La vostra predicció:**

Aquest exercici no necessita `lab.py`: feu servir directament l'ordre `ollama run`.

1. Deseu aquest prompt en una variable de PowerShell:

   ```powershell
   $prompt = "Extreu les dades d'aquesta línia de registre: «ERROR 2026-11-20 14:32 al servidor db-02: connexió rebutjada al port 5432.» Respon en JSON amb les claus nivell, data, hora, servidor i port."
   ```

2. Executeu-lo primer sense `--format` i després amb `--format json` (que demana a Ollama que la resposta sigui JSON), i compareu les dues respostes. Fixeu-vos en la primera i l'última línia de cada una:

   ```powershell
   ollama run gemma3:4b $prompt
   ollama run gemma3:4b --format json $prompt
   ```

3. Repetiu les dues ordres 3 vegades. La temperatura per defecte és 1, així que cada resposta pot ser diferent. La resposta amb `--format json` continua sent JSON pur cada vegada?
4. Mireu el valor del camp `port` a les respostes: és un número o un text?

## Preguntes

1. Per què fallaria `json.loads` amb la primera resposta (la de sense `--format`), si el contingut sembla correcte?

   **Resposta:Perque encara que les dades de dins estiguin be, el model envolta el JSON amb marques de Markdown (```json al principi i ``` al final) o afegeix frases de cortesia. La funcio json.loads de Python espera text JSON pur des del primer caracter ({) fins a l'ultim (}), i en trobar aquests simbols extra dona un error de sintaxi (JSONDecodeError).**

2. Què fa `--format json`? Garanteix que les dades siguin correctes o només que el format sigui vàlid? (Penseu en el camp `port`.)

   **Resposta:Nomes garanteix que l'estructura sintactica sigui JSON valid (sense text extra ni les marques ```json al principi i ``` al final), pero no garanteix que el contingut ni els tipus de dades siguin els que espera el programa. Per exemple, a les meves tres proves sempre ha tornat el camp "port" com a text ("5432" entre cometes) en comptes de fer-ho com a numero enter (5432), i tampoc impediria que el model s'inventes un valor si no l'entengues.**

3. En quin tipus d'aplicació necessitaríeu que el model respongués sempre en JSON?

   **Resposta:En qualsevol programa o automatitzacio on el resultat del model no el llegeixi una persona sino un altre tros de codi. Per exemple, un script que llegeixi fitxers de logs o factures en PDF i guardi cada camp directament dins d'una base de dades o enviï una alerta automatica.**

