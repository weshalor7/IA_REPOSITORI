# Exercici 9: la mida del model

**Objectiu:** comparar un model petit i un de més gran amb els mateixos prompts i la mateixa configuració.

**Predicció (abans de començar):** en què creieu que es notarà més la diferència entre el model petit i el gran?

**La vostra predicció:**

1. Descarregueu la versió d'1B paràmetres (la de 4B ja la teniu de la Preparació):

   ```
   ollama pull gemma3:1b
   ```

2. **Actualitzeu `lab.py`:** demaneu al model aquests dos canvis:
   - `--model`: el model que es fa servir (per defecte, `gemma3:4b`).
   - Després de cada resposta, imprimeix els **tokens per segon**: `eval_count / eval_duration * 1e9` (`eval_duration` és en nanosegons).

   *Pista:* després de cada resposta ha de sortir una línia nova amb els tokens per segon, calculada amb els camps `eval_count` i `eval_duration` de la resposta d'Ollama (que no mesuri el temps ell mateix).

3. **Comproveu-ho** amb aquesta ordre:

   ```powershell
   python lab.py "Hola" --vegades 1 --temperature 0 --num_predict 10 --model gemma3:1b
   ```

   Ha de mostrar els tokens generats, `prompt_eval_count` **i** els tokens per segon. Si en falta alguna cosa de les anteriors, demaneu-li al model que la recuperi.

4. Feu els quatre prompts a cada model, amb temperatura 0. Aquest bucle de PowerShell ho fa tot d'una vegada (8 execucions):

   ```powershell
   $prompts = @(
       "Quantes lletres «r» hi ha a la paraula «strawberry»?",
       "Quantes lletres «r» hi ha a la paraula «ferrocarril»?",
       "Escriu una frase en català sobre Barcelona.",
       "Quant fa 17 × 23? Explica-ho pas a pas."
   )
   foreach ($model in "gemma3:1b", "gemma3:4b") {
       foreach ($p in $prompts) {
           python lab.py $p --vegades 1 --temperature 0 --model $model
       }
   }
   ```

5. Anoteu a la taula la resposta i la velocitat (tokens per segon) de cada model. La velocitat depèn molt de l'ordinador: sense targeta gràfica serà bastant més baixa.

| Prompt | gemma3:1b | gemma3:4b |
| :- | :- | :- |
| Lletres «r» a «strawberry» (la resposta correcta és 3) | 2 (Incorrecte)|2 (Incorrecte) |
| Lletres «r» a «ferrocarril» (la resposta correcta és 4) |3 (Incorrecte) | 2 (Incorrecte)|
| Frase en català (s'entén? té errors?) | S'entén, però no fa cas| Sí, s'entén perfecte, només dona 1 frase i sense errors de català.|
| 17 × 23 (la resposta correcta és 391) | 85 (Incorrecte, posa que 17×20 = 34)| 391 (Correcte)|
| Ha respost en català? |No a tot Sí, totes en català. |
| Velocitat (tokens per segon) | 60.50 – 68.99|20.92 – 23.62 |

## Preguntes

1. Quines diferències de qualitat observeu entre els dos models?

   **Resposta:Es nota moltissima diferencia. El model gran (gemma3:4b) fa cas al que li demanes, escriu molt be en catala sense errors i encerta la multiplicacio (391). En canvi, el model petit (gemma3:1b) s'inventa paraules en catala com "Potig fer", fa malament el calcul (diu que dona 85) i fins i tot se'n va a respondre en italia sense que li demanem. Tot i aixo, tots dos fallen comptant les lletres "r".**

2. I de velocitat? Quin és l'equilibri entre mida, qualitat i recursos?

   **Resposta:De velocitat el petit (1b) va gairebe tres vegades mes rapid (uns 65 tokens per segon davant dels 22 tokens per segon del 4b). L'equilibri depen del que necessitis: si tens un ordinador amb pocs recursos o vols respostes molt rapides per tasques facils fas servir el petit, pero si necessites que raoni be, faci calculs i no s'equivoqui d'idioma necessites un model mes gran encara que trigui mes.**

3. Per què creieu que comptar lletres és difícil per a un LLM? (Pista: el model veu tokens, no lletres.)

   **Resposta:Perque els models no llegeixen lletra per lletra com nosaltres, sino per trossets de paraules (tokens). Per exemple, la paraula "strawberry" o "ferrocarril" li arriben partides en dos o tres blocs de lletres i no per caracters solts, i per aixo ni el model petit ni el gran les saben comptar be i fallen.**

